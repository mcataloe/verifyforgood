from __future__ import annotations

import json

from customer_accounts_support import build_repositories, load_runtime_module
from verification.backend.shared.customer_accounts import (
    MembershipRecord,
    MembershipRole,
    MembershipStatus,
    OrganizationContextService,
    OrganizationRecord,
    UserRecord,
)


def _response_body(response):
    return json.loads(response["body"])


def test_register_flow_returns_user_and_access_token(monkeypatch, tmp_path):
    module, _repositories = load_runtime_module(monkeypatch, tmp_path)

    response = module.handle_api_event(
        {
            "httpMethod": "POST",
            "resource": "/v1/auth/register",
            "path": "/v1/auth/register",
            "headers": {"Content-Type": "application/json"},
            "body": json.dumps(
                {
                    "email": "person@example.com",
                    "password": "top-secret-password",
                    "full_name": "Portal Person",
                }
            ),
        },
        None,
    )

    payload = _response_body(response)

    assert response["statusCode"] == 201
    assert payload["data"]["user"]["email"] == "person@example.com"
    assert payload["data"]["user"]["full_name"] == "Portal Person"
    assert payload["data"]["access_token"]
    assert payload["data"]["token_type"] == "Bearer"


def test_duplicate_email_rejection_returns_400(monkeypatch, tmp_path):
    module, _repositories = load_runtime_module(monkeypatch, tmp_path)
    event = {
        "httpMethod": "POST",
        "resource": "/v1/auth/register",
        "path": "/v1/auth/register",
        "headers": {"Content-Type": "application/json"},
        "body": json.dumps({"email": "person@example.com", "password": "top-secret-password"}),
    }

    first = module.handle_api_event(event, None)
    duplicate = module.handle_api_event(event, None)
    payload = _response_body(duplicate)

    assert first["statusCode"] == 201
    assert duplicate["statusCode"] == 400
    assert payload["errors"][0]["message"] == "Email is already registered"


def test_login_validation_requires_password(monkeypatch, tmp_path):
    module, _repositories = load_runtime_module(monkeypatch, tmp_path)

    response = module.handle_api_event(
        {
            "httpMethod": "POST",
            "resource": "/v1/auth/login",
            "path": "/v1/auth/login",
            "headers": {"Content-Type": "application/json"},
            "body": json.dumps({"email": "person@example.com"}),
        },
        None,
    )

    payload = _response_body(response)

    assert response["statusCode"] == 400
    assert payload["errors"][0]["message"] == "password must be at least 8 characters"


def test_invalid_password_returns_401(monkeypatch, tmp_path):
    module, _repositories = load_runtime_module(monkeypatch, tmp_path)
    register_response = module.handle_api_event(
        {
            "httpMethod": "POST",
            "resource": "/v1/auth/register",
            "path": "/v1/auth/register",
            "headers": {"Content-Type": "application/json"},
            "body": json.dumps({"email": "person@example.com", "password": "top-secret-password"}),
        },
        None,
    )
    assert register_response["statusCode"] == 201

    response = module.handle_api_event(
        {
            "httpMethod": "POST",
            "resource": "/v1/auth/login",
            "path": "/v1/auth/login",
            "headers": {"Content-Type": "application/json"},
            "body": json.dumps({"email": "person@example.com", "password": "wrong-pass"}),
        },
        None,
    )

    payload = _response_body(response)

    assert response["statusCode"] == 401
    assert payload["errors"][0]["message"] == "Invalid email or password"


def test_auth_me_returns_current_user_and_active_organization_context(monkeypatch, tmp_path):
    module, _repositories = load_runtime_module(monkeypatch, tmp_path)
    register_response = module.handle_api_event(
        {
            "httpMethod": "POST",
            "resource": "/v1/auth/register",
            "path": "/v1/auth/register",
            "headers": {"Content-Type": "application/json"},
            "body": json.dumps(
                {
                    "email": "person@example.com",
                    "password": "top-secret-password",
                    "full_name": "Portal Person",
                }
            ),
        },
        None,
    )
    register_payload = _response_body(register_response)
    access_token = register_payload["data"]["access_token"]
    organization_response = module.handle_api_event(
        {
            "httpMethod": "POST",
            "resource": "/v1/organizations",
            "path": "/v1/organizations",
            "headers": {
                "Authorization": f"Bearer {access_token}",
                "Content-Type": "application/json",
            },
            "body": json.dumps({"name": "Verify For Good Org"}),
        },
        None,
    )
    organization_payload = _response_body(organization_response)

    response = module.handle_api_event(
        {
            "httpMethod": "GET",
            "resource": "/v1/auth/me",
            "path": "/v1/auth/me",
            "headers": {"Authorization": f"Bearer {access_token}"},
        },
        None,
    )

    payload = _response_body(response)

    assert response["statusCode"] == 200
    assert payload["data"]["user"]["email"] == "person@example.com"
    assert payload["data"]["user"]["full_name"] == "Portal Person"
    assert payload["data"]["organization_context"]["organization_name"] == "Verify For Good Org"
    assert len(payload["data"]["available_organizations"]) == 1
    assert (
        payload["data"]["available_organizations"][0]["organization_name"]
        == "Verify For Good Org"
    )
    assert (
        payload["data"]["organization_context"]["organization_id"]
        == organization_payload["data"]["organization_id"]
    )
    assert payload["data"]["organization_context"]["membership"]["role"] == "admin"


def test_auth_me_excludes_soft_deleted_organizations(monkeypatch, tmp_path):
    module, _repositories = load_runtime_module(monkeypatch, tmp_path)
    register_response = module.handle_api_event(
        {
            "httpMethod": "POST",
            "resource": "/v1/auth/register",
            "path": "/v1/auth/register",
            "headers": {"Content-Type": "application/json"},
            "body": json.dumps(
                {
                    "email": "person@example.com",
                    "password": "top-secret-password",
                    "full_name": "Portal Person",
                }
            ),
        },
        None,
    )
    register_payload = _response_body(register_response)
    access_token = register_payload["data"]["access_token"]
    organization_response = module.handle_api_event(
        {
            "httpMethod": "POST",
            "resource": "/v1/organizations",
            "path": "/v1/organizations",
            "headers": {
                "Authorization": f"Bearer {access_token}",
                "Content-Type": "application/json",
            },
            "body": json.dumps({"name": "Verify For Good Org"}),
        },
        None,
    )
    organization_payload = _response_body(organization_response)
    delete_response = module.handle_api_event(
        {
            "httpMethod": "DELETE",
            "resource": "/v1/organizations/current",
            "path": "/v1/organizations/current",
            "headers": {
                "Authorization": f"Bearer {access_token}",
                "Content-Type": "application/json",
                "X-Portal-Account-Id": organization_payload["data"]["account_id"],
                "X-Portal-Workspace-Id": organization_payload["data"]["workspace_id"],
            },
            "body": json.dumps({"slug": organization_payload["data"]["slug"]}),
        },
        None,
    )

    response = module.handle_api_event(
        {
            "httpMethod": "GET",
            "resource": "/v1/auth/me",
            "path": "/v1/auth/me",
            "headers": {"Authorization": f"Bearer {access_token}"},
        },
        None,
    )
    payload = _response_body(response)

    assert delete_response["statusCode"] == 200
    assert response["statusCode"] == 200
    assert payload["data"]["available_organizations"] == []
    assert payload["data"]["organization_context"] is None


def test_auth_me_returns_null_organization_context_without_membership(monkeypatch, tmp_path):
    module, _repositories = load_runtime_module(monkeypatch, tmp_path)
    register_response = module.handle_api_event(
        {
            "httpMethod": "POST",
            "resource": "/v1/auth/register",
            "path": "/v1/auth/register",
            "headers": {"Content-Type": "application/json"},
            "body": json.dumps(
                {
                    "email": "person@example.com",
                    "password": "top-secret-password",
                    "full_name": "Portal Person",
                }
            ),
        },
        None,
    )
    register_payload = _response_body(register_response)
    access_token = register_payload["data"]["access_token"]

    response = module.handle_api_event(
        {
            "httpMethod": "GET",
            "resource": "/v1/auth/me",
            "path": "/v1/auth/me",
            "headers": {"Authorization": f"Bearer {access_token}"},
        },
        None,
    )

    payload = _response_body(response)

    assert response["statusCode"] == 200
    assert payload["data"]["available_organizations"] == []
    assert payload["data"]["organization_context"] is None


def test_organization_context_service_prefers_latest_active_membership(tmp_path):
    repositories = build_repositories(tmp_path)
    users = repositories.users
    organizations = repositories.organizations
    memberships = repositories.memberships

    user = users.create(
        UserRecord(
            user_id=None,
            email="person@example.com",
            normalized_email="person@example.com",
            full_name="Portal Person",
            created_at="2026-03-25T00:00:00+00:00",
            updated_at="2026-03-25T00:00:00+00:00",
        )
    )
    older_org = organizations.create(
        OrganizationRecord(
            organization_id=None,
            name="Older Org",
            slug="older-org",
            created_at="2026-03-25T00:00:00+00:00",
            updated_at="2026-03-25T00:00:00+00:00",
        )
    )
    newer_org = organizations.create(
        OrganizationRecord(
            organization_id=None,
            name="Newer Org",
            slug="newer-org",
            created_at="2026-03-26T00:00:00+00:00",
            updated_at="2026-03-26T00:00:00+00:00",
        )
    )
    memberships.create(
        MembershipRecord(
            organization_id=older_org.organization_id,
            user_id=user.user_id,
            role=MembershipRole.ADMIN,
            status=MembershipStatus.ACTIVE,
            created_at="2026-03-25T00:00:00+00:00",
            updated_at="2026-03-25T00:00:00+00:00",
        )
    )
    memberships.create(
        MembershipRecord(
            organization_id=newer_org.organization_id,
            user_id=user.user_id,
            role=MembershipRole.USER,
            status=MembershipStatus.ACTIVE,
            created_at="2026-03-26T00:00:00+00:00",
            updated_at="2026-03-27T00:00:00+00:00",
        )
    )

    resolved = OrganizationContextService(
        organizations=organizations,
        memberships=memberships,
    ).resolve_for_user(user_id=user.user_id)

    assert resolved is not None
    assert resolved.organization_id == newer_org.organization_id
    assert resolved.organization_name == "Newer Org"
    assert resolved.membership["role"] == "user"


def test_organization_context_service_lists_active_memberships_in_priority_order(tmp_path):
    repositories = build_repositories(tmp_path)
    users = repositories.users
    organizations = repositories.organizations
    memberships = repositories.memberships

    user = users.create(
        UserRecord(
            user_id=None,
            email="person@example.com",
            normalized_email="person@example.com",
            full_name="Portal Person",
            created_at="2026-03-25T00:00:00+00:00",
            updated_at="2026-03-25T00:00:00+00:00",
        )
    )
    alpha_org = organizations.create(
        OrganizationRecord(
            organization_id=None,
            name="Alpha Org",
            slug="alpha-org",
            created_at="2026-03-25T00:00:00+00:00",
            updated_at="2026-03-25T00:00:00+00:00",
        )
    )
    beta_org = organizations.create(
        OrganizationRecord(
            organization_id=None,
            name="Beta Org",
            slug="beta-org",
            created_at="2026-03-26T00:00:00+00:00",
            updated_at="2026-03-26T00:00:00+00:00",
        )
    )
    memberships.create(
        MembershipRecord(
            organization_id=alpha_org.organization_id,
            user_id=user.user_id,
            role=MembershipRole.ADMIN,
            status=MembershipStatus.ACTIVE,
            created_at="2026-03-25T00:00:00+00:00",
            updated_at="2026-03-25T00:00:00+00:00",
        )
    )
    memberships.create(
        MembershipRecord(
            organization_id=beta_org.organization_id,
            user_id=user.user_id,
            role=MembershipRole.USER,
            status=MembershipStatus.ACTIVE,
            created_at="2026-03-26T00:00:00+00:00",
            updated_at="2026-03-27T00:00:00+00:00",
        )
    )

    resolved = OrganizationContextService(
        organizations=organizations,
        memberships=memberships,
    ).list_for_user(user_id=user.user_id)

    assert [item.organization_id for item in resolved] == [beta_org.organization_id, alpha_org.organization_id]
    assert resolved[0].membership["role"] == "user"
    assert resolved[1].membership["role"] == "admin"


def test_organization_context_service_ignores_soft_deleted_organizations(tmp_path):
    repositories = build_repositories(tmp_path)
    users = repositories.users
    organizations = repositories.organizations
    memberships = repositories.memberships

    user = users.create(
        UserRecord(
            user_id=None,
            email="person@example.com",
            normalized_email="person@example.com",
            full_name="Portal Person",
            created_at="2026-03-25T00:00:00+00:00",
            updated_at="2026-03-25T00:00:00+00:00",
        )
    )
    alpha_org = organizations.create(
        OrganizationRecord(
            organization_id=None,
            name="Alpha Org",
            slug="alpha-org",
            created_at="2026-03-25T00:00:00+00:00",
            updated_at="2026-03-25T00:00:00+00:00",
        )
    )
    memberships.create(
        MembershipRecord(
            organization_id=alpha_org.organization_id,
            user_id=user.user_id,
            role=MembershipRole.ADMIN,
            status=MembershipStatus.ACTIVE,
            created_at="2026-03-25T00:00:00+00:00",
            updated_at="2026-03-25T00:00:00+00:00",
        )
    )
    organizations.soft_delete(
        alpha_org.organization_id,
        deleted_at="2026-03-27T00:00:00+00:00",
        deleted_by_user_id=user.user_id,
    )

    resolved = OrganizationContextService(
        organizations=organizations,
        memberships=memberships,
    ).list_for_user(user_id=user.user_id)

    assert resolved == []


