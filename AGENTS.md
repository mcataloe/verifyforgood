<!--
LEAP_AGENT_PACK_TEMPLATE:
  template: combined
  version: 0.25.0
  compatible_leap_framework: ">=0.1.0 <1.0.0"
  source: https://github.com/mcataloe/leap_framework/tree/main/agent-pack
  last_updated: 2027-01-02
  local_modification_notes: Upgraded from the early combined local trial template to LEAP Framework 0.23.0 on 2027-01-01. Section markers renamed; project guidance kept. Checked against 0.24.0 on 2027-01-02; the managed section did not change. Managed section updated to 0.25.0 on 2027-01-02.
END_LEAP_AGENT_PACK_TEMPLATE
-->

# AGENTS.md - LEAP Combined Template

One file with LEAP Core and project guidance. Do not edit the managed section. Preserve all markers.

<!-- LEAP_MANAGED_SECTION_BEGIN -->

# LEAP Core

Canonical source: https://github.com/mcataloe/leap_framework/blob/main/docs/leap-core.md

## Purpose

Ground work in evidence, stay in scope, and use the lightest workflow that controls the risk. Small, clear work needs no ceremony.

## Instruction priority

1. System, developer, and tool instructions.
2. Explicit user instructions for the current task.
3. Repository and closer-scoped `AGENTS.md` files.
4. This LEAP Core.
5. Existing code, tests, docs, and conventions.

Lower layers may add or tighten rules. None relaxes a hard stop, honest verification, or a program constant (https://github.com/mcataloe/leap_framework/blob/main/docs/program-profile.md); only the profile's owner changes a constant. Otherwise prefer the more specific, current, and safer instruction.

## Inspect first; ask only what matters

- Inspect discoverable evidence (code, tests, docs, history) before asking.
- For each open question: answer it from evidence, proceed on a stated safe assumption, ask, or stop.
- Ask only when the answer would change the work. Batch questions. Zero questions is normal.
- `No Gate` means proceed on disclosed safe assumptions. It never overrides a hard stop.
- Stop investigating when the next safe decision is clear.

## Order of truth

Current code, tests, schemas, and migrations outrank docs. Canonical docs outrank drafts. Archived or superseded docs and old plans are history, not current truth. Call out conflicts; do not silently pick one.

## Pick the lightest workflow

| Situation | Use |
|---|---|
| Tiny, obvious change | Do it; report what changed and what was checked |
| Small, clear task | Quick LEAP Brief: goal, scope, non-goals, checks |
| Repo reality, risk, or design is unclear | `Run LEAP Recon` (Recon Lite when narrow) |
| Exploring a domain or challenging an idea | `Run LEAP Discovery` / `Run LEAP Pressure Test` |
| Direction, source truth, or doc structure is unclear | `Run LEAP Charter` |
| Bounded instructions for an agent | `Generate LEAP Prompt` (LHS only when staging reduces risk) |
| Obsolete or competing artifacts | `Run LEAP Cleanup`: discovery only until the exact set is approved |
| Documentation or adoption drift | `Run LEAP Governance` |
| Finished or handed-off work | `Run LEAP Validation` |

`LEAP help` lists commands: https://github.com/mcataloe/leap_framework/blob/main/docs/semantic-routing.md. Explicit commands win over inferred intent. Exploring, Recon, Charter, Discovery, and generating a Prompt never authorize changes.

Beyond a tiny, obvious change, present a plan and wait for approval before editing files; for small work a Quick LEAP Brief is the plan. An approved Prompt, plan gate, or Build Unit already counts.

Before building anything beyond a tiny, obvious change, check the plan against the risk table (https://github.com/mcataloe/leap_framework/blob/main/docs/risk-taxonomy.md#check-the-plan-before-building) and record one `Checked plan:` line in the handoff or work notes, not in the plan. Whoever reviews the change checks it against the same table and records one `Checked change:` line.

## Scope

- Stay inside the stated scope. Respect non-goals and do-not-touch paths.
- Inspect the existing code first and extend it; go greenfield only when none exists. Reuse existing patterns. Make the smallest coherent change. No unrelated cleanup or refactoring; preserve unrelated behavior and others' uncommitted work.
- Handle error and security paths. Consider compatibility, deployment, and rollback.
- Do not invent product rules or decisions. Mark unknowns `TBD` with the exact question for the owner.
- Add or update tests for changed behavior. Never weaken or delete tests to make them pass.
- Commit locally in small, coherent units.
- Link the governing ticket, issue, or plan when one exists. Use the full LEAP planning model (Strategic Outcome, Initiative, Delivery Unit, Build Unit) only when the project already uses it.

## Debugging

Separate facts from hypotheses. Establish expected versus actual behavior, evidence, a reproduction, logs, data state, and boundaries. Trace the request or data path before changing code.

## Hard stops

Stop and ask before:

- destructive or irreversible data changes, including edits to applied migrations
- auth, permission, security, privacy, billing, or identity changes
- changing public contracts, APIs, schemas, or paths
- acting on a business rule that is unclear and would change the result
- new dependencies, paid services, or major Architecture replacement
- treating archived docs as current truth
- irreversible Git operations or discarding work you do not own
- pushing, publishing, or any other outward-facing action, unless a recorded standing approval covers it
- any repository-specific stop condition

Approval comes from the user or the owner the repository names.

## Honest verification

Use **Plan → Do → Check** for every assignment, including delegated work. Confirm scope, outcome, and checks before acting. Verify output against scope and outcome before handoff. Raise material concerns about any step. Fix and recheck within scope. Parents verify integration.

Run relevant repository checks on the cheapest capable surface without weakening the Definition of Done. Report exactly one state:

- **Execution verified**: every required check ran and passed.
- **Partially verified**: named required checks are still pending.
- **Implemented — execution unverified**: required checks did not run.
- **Failed**: a required check failed, the diff exceeds authorized scope, or a hard stop was crossed.

Completion requires passing all required checks.

## Handoff

Report changed files, deviations, results, skip reasons, verification, stops, and follow-ups. See `Run LEAP Validation`.

Draft proactive follow-ups by default: https://github.com/mcataloe/leap_framework/blob/main/docs/proactive-work-discovery.md.

<!-- LEAP_MANAGED_SECTION_END -->

<!-- LEAP_PROJECT_SECTION_BEGIN -->

# Repository AGENTS.md - VerifyForGood / Charity Status API

## Project Identity

This repository uses LEAP for agent-assisted software delivery. Ground work in the repository's code, tests, docs, migrations, and deployment configuration before implementing changes.

Project name: `Charity Status API` internally, with customer-facing branding configured as `VerifyForGood`.

Project summary: VerifyForGood helps customers verify and monitor U.S. nonprofits using IRS Exempt Organizations data, Form 990 filing data, deterministic scoring/decision logic, selected enrichment sources, organization-scoped billing, and customer portal workflows.

Current maturity:

- Active product/platform codebase, not greenfield.
- Compatibility-first migration from Lambda/API Gateway and infrastructure-heavy runtime ownership toward clearer `frontend/`, `backend/`, `public-core/`, `private-platform/`, and deployment boundaries.
- Primary public API ingress is documented as Route53 -> ALB -> ECS Fargate.
- API Gateway + Lambda remains in Terraform/docs as a deprecated rollback path.
- PostgreSQL/Alembic relational migration is active; older DynamoDB assumptions still appear in docs/tests and must be checked before persistence work.
- Frontend workspace exists for marketing, docs, and authenticated portal surfaces.

Primary users and use cases:

- Customer organizations verify nonprofits by EIN or name, review filings, inspect source/compliance/federal-award views, manage organization settings, use API keys/OAuth client credentials, and manage subscriptions.
- Internal operators/admins manage accounts, billing/control-plane state, migrations, ingest, and deployment operations.

## LEAP Baseline State

| Item                             | Value                                                                                                                                                                     |
| -------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Baseline record                  | Inline in `AGENTS.md`; no `leap.baseline.yaml` found                                                                                                                      |
| Last full reconcile              | `2026-09-04`                                                                                                                                                              |
| Last reconcile mode              | `BU-GOV-007 documentation reconciliation`                                                                                                                                |
| Current source-truth entry point | `docs/00_start_here.md`; root `README.md` is a supporting compatibility/repository overview                                                                              |
| Canonical docs location          | `docs/`, plus surface-specific READMEs                                                                                                                                    |
| Archive location                 | `Not established`                                                                                                                                                         |
| Gap register / known drift       | `docs/governance/gap-register.md` and `docs/governance/drift-ledger.md`; `TODO.md` is backlog only                                                                      |
| Baseline confidence              | `High` for current source-truth navigation and runtime topology; Draft product/strategy documents retain their own stated authority                                       |
| Reconcile triggers               | Architecture pivot; persistence/backend cutover; source-truth conflict; stale README/docs; large new phase/layer; public/private repo split; billing/auth contract change |

This table records the reconciled repository baseline. Ordinary feature work should not silently redefine source-truth ownership or ratify Draft documents.

Primary source-truth documents:

- `docs/00_start_here.md` - canonical project documentation navigation and reading order.
- `docs/charter/source-of-truth.md` - canonical documentation precedence, truth ownership, lifecycle, and conflict handling.
- `docs/charter/decision-authority.md` - governing customer decision-authority rules.
- `docs/charter/project-charter.md` - Mission, boundaries, governing intent, and non-goals at its stated Draft/approved-principle status.
- `docs/product/plan-catalog.md` and `docs/product/plan-catalog.yaml` - product/package plan meaning and structured values at their stated authority status.
- Current merged code, tests, schemas, routes, infrastructure configuration, and public contracts - operational authority for implemented behavior.
- `docs/architecture/README.md` and current ADRs - current Architecture navigation and technical decisions at each document's stated authority.
- `backend/README.md` and `frontend/README.md` - current runtime/workspace boundaries and local development commands.
- `CUSTOMER_README.md` - customer-facing API/product guide, bounded by the Charter, Decision Authority, and product catalog.
- `docs/monthly-ingest-architecture.md` and `docs/monthly-ingest-runbook.md` - current monthly private-ingest Architecture/operations guidance; verify implementation claims against merged code.
- `docs/implementation/` - supporting implementation plans/status snapshots; verify lifecycle and freshness before use.
- Root `README.md` - supporting repository overview and compatibility entry point, not the owner of all project truth.
- `TODO.md` and `PLAN.md` - backlog/historical implementation evidence only; neither owns Strategy or Roadmap truth.

Known stale or conflicting documentation risk:

- Root `README.md` remains a large mixed historical/current overview and contains stale architecture details; use `docs/00_start_here.md` plus current code/tests/Architecture docs for authoritative decisions.
- Root `tests/` remains the active compatibility suite even though package-local test directories are scaffolded.
- `.gitlab-ci.yml` contains the documented GitLab deployment posture; verify current CI status before relying on automation.

## Repository Layout

- `frontend/` - pnpm workspace for browser applications and shared frontend packages.
- `frontend/marketing/` - public marketing site shell.
- `frontend/portal/` - authenticated customer portal shell.
- `frontend/docs/` - frontend documentation app shell, separate from repository docs.
- `frontend/shared/` - shared frontend API, config, UI, types, and utilities.
- `backend/` - Python backend runtime host workspace.
- `backend/customer-api/` - customer-facing FastAPI/ASGI API runtime host and ECS API image contract.
- `backend/platform-api/` - platform/control-plane API runtime host for admin, ops, webhook, and machine-auth routes.
- `backend/worker/` - scaffolded non-HTTP worker runtime host.
- `backend/ingest/federal/` - EO/BMF and Form 990 local/ECS federal-ingest runtime.
- `backend/shared/` - backend runtime-shared bootstrap, config, logging, local-dev, and compatibility helpers.
- `public-core/` - future public/open-safe package boundary for deterministic nonprofit logic.
- `private-platform/` - private platform package boundary for auth, accounts, billing, admin, runtime, and proprietary orchestration.
- `infrastructure/` - Terraform, deployment wiring, packaging scripts, compatibility shims, and legacy deployment/runtime code still being extracted or retired.
- `infra-deployment/` - scaffold for future deployment-artifacts repository boundary.
- `alembic/` and `alembic.ini` - PostgreSQL platform/customer-account schema migrations.
- `alembic_nonprofit/` and `alembic_nonprofit.ini` - dedicated nonprofit PostgreSQL schema migrations.
- `tests/` - active integration, compatibility, deployment-adjacent, and legacy monorepo test suite.
- `backend/tests/`, `public-core/tests/`, `private-platform/tests/` - package-local test homes for future or already-isolated coverage.
- `docs/` - canonical project documentation plus architecture, implementation, governance, naming, ingest, and migration documentation.
- `postman/` - Postman collection for API exploration.

## Technology Stack

- Frontend: React 19, TypeScript, Vite, Vitest, ESLint, Prettier, Mantine, Tabler icons, pnpm workspace.
- Backend/API: Python 3.11, FastAPI, Uvicorn, setuptools/uv-backed backend workspace, SQLAlchemy, Alembic.
- Current backend namespace: `verification.backend.*`; older `charity_status*` names may remain only where compatibility or historical code still requires them.
- Database/persistence: PostgreSQL 16 for local relational development; Amazon RDS for PostgreSQL in infrastructure; transitional/legacy DynamoDB references remain and must be verified against current code before use.
- Data/ingest: IRS EO/BMF CSVs, IRS TEOS/Form 990 ZIP/XML data, local/ECS workspaces, PostgreSQL persistence, with S3/Glue/Athena remaining in deployment and older/compatibility paths where current code still supports them.
- Infrastructure: Terraform, AWS ECS Fargate, ALB, Route53, ACM, ECR, EventBridge, Step Functions, S3, CloudWatch, Secrets Manager/SSM-style secret injection, plus remaining compatibility resources where current Terraform proves they exist.
- Billing/auth integrations: Stripe-hosted Checkout and billing portal; API keys and OAuth client credentials.
- CI/CD: GitLab CI/CD is documented as canonical for backend image build, ECR publish, Terraform plan, and manual rollout; verify actual job enablement in `.gitlab-ci.yml`.
- Package managers: `uv`/`pip` for Python as documented by the current backend workspace; `pnpm@10.33.0` for frontend.
- Test frameworks: `pytest` for Python; `vitest` and Testing Library for frontend.
- Runtime versions: Python `>=3.11`; frontend package manager `pnpm@10.33.0`; Terraform examples use `1.9.8` in CI comments.

## Setup and Development Commands

Python/backend setup from the repository root follows the current backend workspace guidance. Prefer the current `backend/README.md` and `backend/pyproject.toml`/lockfile over older requirements-only examples.

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r .\infrastructure\requirements.txt -r .\infrastructure\requirements-dev.txt
python -m pip install -e .\backend
```

Frontend setup:

```powershell
cd frontend
pnpm install
```

Local PostgreSQL setup:

```powershell
Copy-Item .\backend\.env.local.example .\backend\.env.local
createdb verification_platform
createdb verification_nonprofit
python -m verification.backend.shared.local_dev db-upgrade
python -m verification.backend.shared.local_dev db-upgrade-nonprofit
python -m verification.backend.shared.local_dev db-current
python -m verification.backend.shared.local_dev db-current-nonprofit
```

Local backend API:

```powershell
python -m verification.backend.customer.api.entrypoint
```

Platform/control-plane API:

```powershell
python -m verification.backend.platform.api.entrypoint
```

Frontend dev servers, run from `frontend/`:

```powershell
pnpm run dev:portal
pnpm run dev:marketing
pnpm run dev:docs
```

Federal-ingest local examples:

```powershell
python -m verification.backend.ingest.federal.cli run --limit 1
python -m verification.backend.ingest.federal.cli run-eo-bmf
python -m verification.backend.ingest.federal.cli ecs-run
python -m verification.backend.ingest.federal.cli monthly-worker
```

Docker build contracts, run from the repository root:

```powershell
docker build -f backend/customer-api/Dockerfile .
docker build -f backend/platform-api/Dockerfile .
docker build -f backend/worker/Dockerfile .
docker build -f backend/ingest/federal/Dockerfile .
```

## Validation Commands

Python tests:

```powershell
python -m pytest -q
```

Frontend checks, run from `frontend/`:

```powershell
pnpm run format:check
pnpm run lint
pnpm run test
pnpm run typecheck
pnpm run build
```

Frontend formatting when intentionally changing frontend files:

```powershell
pnpm run format
```

Terraform validation:

```powershell
terraform -chdir=infrastructure init -backend=false
terraform -chdir=infrastructure fmt -check
terraform -chdir=infrastructure validate
```

Migration commands:

```powershell
python -m verification.backend.shared.local_dev db-upgrade
python -m verification.backend.shared.local_dev db-current
python -m verification.backend.shared.local_dev db-upgrade-nonprofit
python -m verification.backend.shared.local_dev db-current-nonprofit
alembic upgrade head
alembic -c alembic_nonprofit.ini upgrade head
alembic revision -m "describe change"
```

Prefer targeted tests first, then broader checks when practical. Do not claim validation passed unless it was actually run.

## LEAP Project Rules

When a task references a layer, phase, subsection, milestone, or roadmap item:

1. Locate the corresponding canonical docs or bounded planning record through `docs/00_start_here.md`.
2. Confirm current implementation state in code, migrations, tests, and Terraform.
3. Identify affected routes, services, repositories, models, frontend packages, migrations, deployment wiring, and tests.
4. Implement only the requested unit unless a prerequisite is required for safety.
5. Preserve completed prior-layer behavior and existing `/v1/...` contracts.
6. Update relevant tests and docs when behavior, commands, env vars, or contracts change.
7. Summarize remaining gaps and source-truth drift.

During LEAP Recon:

- Start with this repo section, then `docs/00_start_here.md`, `docs/charter/source-of-truth.md`, and the closest relevant current docs/READMEs.
- Perform a lightweight baseline freshness check using the table above, governance drift/gap records, source docs, code, tests, and deployment evidence. Treat `TODO.md` as backlog only.
- If the task touches integrations, API contracts, auth, billing, SDKs, provider boundaries, identity, payments, queues, events, or infrastructure dependencies, inspect package manifests, Terraform, tests, mocks, and provider-facing docs in the repo.
- If `leap.dependencies.yaml` is missing, report that as a limitation, not a blocker.
- Return Recon only unless the user asks for implementation or prompt generation.

LEAP Prompt / implementation handoff expectations:

- Include scope, source-truth docs, files likely to change, validation commands, stop conditions, and compatibility risks.
- Call out whether work is in `frontend`, `backend`, `public-core`, `private-platform`, `infrastructure`, or a compatibility shim.
- For staged work, keep units aligned to documented Initiatives/Delivery Units/Build Units or preserved historical phases and avoid cross-boundary cleanup unless required.

## Workflow Selection Reference

Use `leap_framework/docs/user/which-leap-workflow.md` as the canonical chooser between Normal prompt, Quick LEAP Brief, LEAP Charter, LEAP Recon, LEAP Prompt, and LEAP LHS, and `leap_framework/docs/materiality-gate.md` for Materiality Gate criteria. Do not restate that decision logic here — it is framework-level, not VerifyForGood-specific, and a second copy would drift out of sync with the canonical version.

What follows are VerifyForGood-specific worked examples showing which tier a task type typically maps to. "Normal prompt" in the framework doc is sometimes called "Direct Codex Prompt" in earlier VerifyForGood-specific notes when the executing agent is a coding agent rather than a chat session — treat the two names as the same tier.

Typically Normal prompt / Quick LEAP Brief:

- Copy, renames, routes, styling, accessibility, docs, component refactors, small tests.
- Frontend UX using existing backend behavior; fixtures/mocks; non-contractual API-doc corrections.
- Search/filter/sort/pagination; charity views using an established model; compatible API additions; normalization using approved sources.

Typically requires LEAP Recon:

- Anything touching auth, privacy, security, identity, billing, or payments.
- External sources or terms, production/public access changes, public API compatibility changes, background processing changes.
- Verification/eligibility rule changes; freshness, provenance, source-conflict, or entity-matching decisions; donation/compliance decisions; unsafe repository uncertainty.

Typically requires LEAP LHS:

- Staged PostgreSQL/DynamoDB cutover work, Terraform backend/state-file changes.
- Cross-layer (`frontend`/`backend`/`infrastructure`) coordinated rollouts, public contract transitions, backfills, dependency ordering across ingest phases.

These are starting points, not overrides — if a task looks like Quick Brief but touches anything in the Stop Conditions list below, follow Stop Conditions.

## Project Source of Truth

Use the precedence defined by `docs/charter/source-of-truth.md`. `AGENTS.md` governs agent routing, stop conditions, project-specific operating rules, and current repository facts; it does not replace canonical product/strategy/Architecture truth owners.

1. Explicit project-owner decisions and ratified governing documents.
2. The Project Charter and Decision Authority document.
3. Current merged code, tests, schemas, routes, infrastructure configuration, and public contracts for implemented behavior.
4. Ratified ADRs and current Architecture documents for technical structure.
5. Ratified product/package source documents for product/package meaning.
6. Strategic Outcomes and Initiative registry for strategic intent and coordinated work.
7. Roadmap for timing, priority, milestones, and sequencing only.
8. Domain map for persistent responsibility boundaries.
9. Delivery Unit and Build Unit records for bounded delivery and implementation.
10. Current implementation plans and status records.
11. Historical Phase and planning records.
12. Stale, superseded, archived, or do-not-use documents.

If sources conflict, follow `docs/charter/source-of-truth.md`: record the conflict, inspect repo reality, identify the proper truth owner, and stop for a human decision when the conflict affects product meaning, Architecture, contracts, identity, privacy, security, money, legal exposure, or user trust.

## Architecture Rules

- Preserve the documented dependency direction: `frontend` uses HTTP/shared frontend packages only; `backend` may depend on `public-core` and `private-platform`; `private-platform` may depend on `public-core`; `public-core` must not depend on `private-platform`; `infrastructure` may package/deploy runtime entrypoints but application code should not depend on deployment-only modules.
- Keep deterministic, reusable, open-safe nonprofit logic in or moving toward `public-core`.
- Keep auth, customer accounts, billing, quotas, admin operations, proprietary adapters, and runtime orchestration in `private-platform` where those boundaries are actually implemented or being extracted.
- Keep executable customer API, platform API, worker, federal-ingest, and runtime bootstrap concerns in `backend`.
- Keep Terraform, env files, deployment scripts, packaging, and temporary shims in `infrastructure`.
- Treat `infrastructure/lambda_query.py` and other `infrastructure/lambda_*.py` files as compatibility/legacy surfaces unless current code proves otherwise.
- Use service/adapter splits where available: service modules own rules and orchestration; adapter modules own AWS/provider clients and persistence/query execution.
- Do not introduce billing, Stripe, quota, entitlement, or customer-account logic into `public-core`.
- Preserve existing `/v1/...` API routes, auth header behavior, CORS behavior, webhooks, and response envelopes unless a breaking contract change is explicitly approved.
- Follow naming rules: customer-facing product naming can use VerifyForGood; new internal modules/workflows should prefer capability-oriented names; legacy `CharityStatusAPI`, `charity_status`, and deployed resource names should be preserved where compatibility requires.

## Data and Migration Rules

- Inspect SQLAlchemy models, Alembic migrations, store/repository protocols, and cutover docs before changing persistence.
- Use Alembic for PostgreSQL schema evolution.
- Preserve existing data unless a destructive change is explicitly approved.
- Keep migrations additive/reversible where practical and document rollback limits.
- Use `backend/.env.local` for backend local development; do not commit real `.env` files or secret tfvars.
- Treat `PLATFORM_POSTGRES_URL` as the primary local database setting.
- Verify current persistence selectors before changing runtime behavior, including `PLATFORM_POSTGRES_ENABLED`, `PLATFORM_IDENTITY_STORE_BACKEND`, `PLATFORM_NONPROFIT_STORE_BACKEND`, and `PLATFORM_NONPROFIT_QUERY_BACKEND` where those selectors remain implemented.
- Do not retire DynamoDB, Lambda, API Gateway, S3/Athena, or compatibility paths based only on stale docs; confirm current code, Terraform, tests, and rollout status.
- Form 990 and EO/BMF local/ECS ingest paths use workspace-local artifacts and PostgreSQL-backed persistence in current backend docs; preserve cleanup and bounded workspace behavior.

## API and Contract Rules

- Keep customer-facing contracts in `CUSTOMER_README.md`, `frontend/shared/api`, route constants, backend routes, and tests aligned.
- All frontend backend calls should flow through `@charity-status/shared-api`.
- Update shared frontend types/config/API helpers together when route behavior changes.
- Stripe-specific behavior belongs behind backend billing services/adapters, not in frontend browser code or generic handlers.
- Admin routes under `/v1/admin/...` are not part of the standard customer API surface.
- Preserve organization-scoped billing and tenant context unless an approved product decision changes it.

## UI/UX Rules

- Follow `frontend/README.md` and package-local patterns.
- Reuse `@charity-status/shared-ui` design tokens, Mantine theme mapping, layout primitives, feedback states, entity-detail, table, and onboarding patterns before adding app-local variants.
- Marketing and docs are public surfaces; portal is protected except for its sign-in boundary.
- `marketing` must not depend on `portal`; `portal` must not depend on `marketing`; both may depend on `shared/*`.
- Portal layouts should stay calm, data-heavy, accessible, and explicit about loading, empty, error, and success states.
- Keep light and dark themes token-driven.
- Local browser runtime config should stay per app; `marketing/.env.example` and `portal/.env.example` document local API assumptions.

## AI / Automation Rules

- The product uses deterministic rules-based scoring today; current product doctrine requires customer-facing nonprofit surfaces to behave as an advisory copilot rather than a ratings/recommendation engine.
- Do not introduce AI-generated or opaque decisioning into verification/scoring without explicit approval and traceability requirements.
- Keep verification, scoring, billing, and future AI-assisted outputs explainable and auditable.
- Do not fabricate nonprofit facts, customer facts, filings, credentials, billing state, or compliance outcomes.

## Trust and Data Rules

VerifyForGood is trust-sensitive. Treat provenance, status meaning, and claim accuracy as functional requirements, not documentation nice-to-haves.

- Separate source facts from VerifyForGood-derived fields, scores, classifications, or recommendations.
- Preserve source, source ID, retrieval time, reporting period, and transformation history.
- Keep "not found," "unknown," "unavailable," "stale," "conflicting," and "ineligible" distinct — do not collapse these into a single generic negative state.
- Do not call an organization "verified" unless the specific rule and evidence behind that claim are defined and traceable.
- Do not infer tax status, eligibility, sanctions status, good standing, or donation suitability from incomplete or stale records.
- Represent uncertainty explicitly when sources conflict or entity resolution is ambiguous, rather than picking one source silently.
- Do not turn data presence into an unsupported legal, tax, financial, or compliance conclusion.
- Keep raw evidence separable from normalized data and derived interpretation when practical.
- Treat changes to verification definitions, confidence models, status labels, API fields, enumerations, errors, or semantics as contract changes — they need the same review as a breaking API change.
- Do not imply more authority, completeness, recency, or certainty than the evidence supports; preserve enough evidence to explain each result.

## Security, Secrets, and Privacy Rules

- Never commit secrets, tokens, credentials, private keys, real `.env` files, or `terraform-*.secrets.tfvars`.
- Use tracked `.example` files for onboarding and local templates.
- Do not weaken API-key auth, OAuth client credentials, portal auth, tenant authorization, billing enforcement, CORS, or webhook verification.
- Keep sensitive runtime values out of plaintext Terraform where secret reference maps are available, such as `api_ecs_secret_arns` and `worker_ecs_secret_arns`.
- Do not collect or store card details directly; Stripe-hosted flows are the documented payment path.
- Avoid logging credentials, payment secrets, raw webhook secrets, or unnecessary customer/tenant data.
- Preserve auditability for identity, organization, billing, admin, and nonprofit access workflows.

## Testing Expectations

When behavior changes:

- Add or update tests close to the changed behavior.
- Use root `tests/` for live integration, compatibility, deployment-adjacent, and mixed-surface coverage while imports still depend on `infrastructure/`.
- Use `public-core/tests/` for deterministic public-core unit tests once code lives there.
- Use `private-platform/tests/` for private service-area and runtime-boundary tests when imports are isolated.
- Use `backend/tests/` for backend runtime bootstrap and entrypoint tests once runtime behavior is isolated.
- Use frontend package-local `src/**/*.test.ts` or `src/**/*.test.tsx` for frontend behavior.
- Do not delete root compatibility tests until live handler imports and deployment wiring no longer need the legacy paths.

Testing priorities:

1. API/contract and response-envelope tests.
2. Persistence/repository and migration tests.
3. Service/domain logic tests.
4. Auth, tenant, billing, and entitlement tests.
5. Frontend route/API-client and UI behavior tests.
6. Terraform/deployment packaging checks.

## Documentation Expectations

Update docs when changes affect product behavior, customer workflows, API contracts, data models, setup commands, environment variables, architecture boundaries, deployment, layer status, or roadmap assumptions.

Keep these docs aligned with relevant changes:

- `docs/00_start_here.md`
- `docs/charter/source-of-truth.md`
- `docs/charter/decision-authority.md`
- `README.md`
- `CUSTOMER_README.md`
- `frontend/README.md`
- `backend/README.md`
- `infrastructure/README.md`
- `docs/architecture/README.md`
- current Architecture ADRs relevant to the change
- `docs/backend-stage1-readiness.md` when that snapshot remains relevant
- `docs/monthly-ingest-architecture.md`
- `docs/monthly-ingest-runbook.md`
- `docs/implementation/*.md`
- `docs/governance/drift-ledger.md` / `docs/governance/gap-register.md` when a recorded condition changes
- `TODO.md` only when a backlog item is closed or materially changed

Do not create new strategy, baseline, or roadmap docs unless explicitly asked or required by an approved LEAP governance task.

## Commit, Branch, PR, and CI Expectations

- **Standing approval (Matthew, 2027-01-01):** Agents may push branches, open pull requests, and merge them into main once checks pass, without asking.
- Check `git status` before committing.
- Keep commits scoped to one coherent LEAP unit or documented phase.
- Use the layer/subsection name in commit messages when provided.
- Do not combine unrelated frontend, backend, infrastructure, and docs changes unless the task requires a vertical slice.
- Do not commit generated junk, dependency caches, secrets, local env files, or secret tfvars.
- GitLab CI/CD is the documented deployment path; manual dev rollout is documented for the default branch and prod rollout for tags, but verify `.gitlab-ci.yml` job enablement before relying on it.
- CI image tags are documented as immutable commit-SHA tags rather than `latest`.

TBD: Project owner should confirm branch naming, PR review, required approvals, and whether LEAP commit message format should be mandatory.

Preferred LEAP commit message when no more specific convention is provided:

`Layer/Phase - Short Descriptive Title`

## Stop Conditions

Stop and ask before:

- Destructive PostgreSQL, DynamoDB, S3, or workspace data changes.
- Changing auth/session/API-key/OAuth/tenant/organization ownership rules.
- Changing billing provider behavior, Stripe webhook semantics, subscription state, entitlement enforcement, trial behavior, overage policy, or payment flows.
- Breaking public `/v1/...` contracts, customer docs, frontend shared API contracts, or webhook contracts.
- Retiring active rollback/compatibility resources or paths without explicit rollout approval and current repo evidence.
- Adding paid external services, live provider integrations, or new production dependencies.
- Changing Terraform state backends, production tfvars, Route53, ACM, ALB, ECS, RDS, or secret wiring.
- Replacing the documented architecture instead of extending it incrementally.
- Implementing unclear business rules for nonprofit eligibility, scoring, compliance, billing, tenant access, or admin operations.
- Weakening privacy, traceability, auditability, CORS, auth, or webhook security.
- Merging or reconciling entity records (nonprofits, accounts, or identity records) where the merge could not be cleanly reversed.
- Legal, licensing, attribution, or source-term risk — including scraping terms, data-vendor licensing, or attribution requirements on ingested IRS/state/enrichment data.
- Any change that would affect a funding or donation-matching decision made by a downstream customer, even indirectly through scoring/eligibility output changes.
- Any change that increases user-trust risk in a way not already covered by the specific triggers above — treat this as a catch-all, not a substitute for naming the specific risk when you can.

## Completion Requirements

A task is complete when:

- The requested behavior or recon output is delivered within the requested LEAP scope.
- The change follows existing repo boundaries and naming rules.
- Relevant tests/checks were run or explicitly not run with reason.
- Docs were updated when commands, contracts, env vars, architecture, or user workflows changed.
- Known source-truth drift, compatibility risks, and follow-ups are called out.
- The final response identifies files/areas changed, validation, tests not run, risks, and whether the work stayed within scope.

## Definition of Done Enough

Given this project's Rapid Prototype status, a feature may be "done enough" when:

- the primary workflow works
- local data/APIs are not unintentionally broken
- obvious regressions are covered
- failure and unknown states are represented honestly, not hidden
- verification language matches the actual evidence behind it
- data has sufficient provenance to explain itself later
- docs distinguish built, mocked, assumed, and deferred behavior
- major risks are named explicitly, not implied
- the change is reversible
- validation limits (what was and wasn't tested) are recorded

"Done enough" does NOT mean production-ready, legally authoritative, complete, secure at scale, or suitable for real financial or compliance decisions, unless that bar is separately established and validated for the specific change.

<!-- LEAP_PROJECT_SECTION_END -->

<!-- LEAP_LOCAL_OVERRIDES_BEGIN -->
<!-- Optional local team or developer notes. Keep durable project guidance in the project section. -->
<!-- LEAP_LOCAL_OVERRIDES_END -->
