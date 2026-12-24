"""Shared setup for tests that exercise the SQLAlchemy customer-account stores.

The customer API runtime persists customer accounts in PostgreSQL only. These
helpers build the same tables in a throwaway SQLite file, so tests cover the
stores that the runtime uses.
"""

from __future__ import annotations

import importlib
import sys
from pathlib import Path

from verification.backend.shared.control_plane.sqlalchemy_store import ControlPlaneBase
from verification.backend.shared.customer_accounts import CustomerAccountsBase, build_customer_accounts_engine
from verification.backend.shared.enrichments.organization_settings_stores import OrganizationSettingsBase
from verification.backend.shared.runtime import build_customer_accounts_repositories

RUNTIME_MODULE = "verification.backend.customer.api.runtime"

_RUNTIME_SINGLETONS = (
    "portal_auth_service",
    "portal_organization_service",
    "portal_organization_context_service",
    "portal_membership_service",
    "portal_api_key_service",
    "portal_subscription_service",
    "portal_feature_flag_service",
    "portal_usage_service",
    "portal_audit_log_service",
    "portal_customer_accounts_repositories",
    "auth_context_provider",
    "quota_metering_hook",
)


def create_customer_accounts_database(tmp_path: Path, name: str = "customer_accounts.sqlite3") -> str:
    """Create every table that the customer API runtime reads, and return the database URL."""
    url = f"sqlite+pysqlite:///{tmp_path / name}"
    engine = build_customer_accounts_engine(url)
    for base in (CustomerAccountsBase, ControlPlaneBase, OrganizationSettingsBase):
        base.metadata.create_all(engine)
    engine.dispose()
    return url


def build_repositories(tmp_path: Path):
    """Return the runtime's repository bundle, backed by a new SQLite database."""
    return build_customer_accounts_repositories(
        {
            "PLATFORM_POSTGRES_ENABLED": "true",
            "PLATFORM_POSTGRES_URL": create_customer_accounts_database(tmp_path),
        }
    )


def use_customer_accounts_database(monkeypatch, tmp_path: Path) -> str:
    """Point the runtime's environment at a new SQLite database."""
    url = create_customer_accounts_database(tmp_path)
    monkeypatch.setenv("PLATFORM_POSTGRES_ENABLED", "true")
    monkeypatch.setenv("PLATFORM_POSTGRES_URL", url)
    return url


def load_runtime_module(monkeypatch, tmp_path: Path, *, api_auth_enabled: bool = False):
    """Import a fresh customer API runtime, and return it with its repository bundle."""
    use_customer_accounts_database(monkeypatch, tmp_path)
    monkeypatch.setenv("API_AUTH_ENABLED", "true" if api_auth_enabled else "false")
    monkeypatch.setenv("OAUTH_M2M_ENABLED", "false")
    monkeypatch.setenv("PORTAL_AUTH_TOKEN_SECRET", "test-secret")
    sys.modules.pop(RUNTIME_MODULE, None)
    module = importlib.import_module(RUNTIME_MODULE)
    for name in _RUNTIME_SINGLETONS:
        setattr(module, name, None)
    return module, module._get_portal_customer_accounts_repositories()
