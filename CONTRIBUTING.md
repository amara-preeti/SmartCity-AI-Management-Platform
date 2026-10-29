# 🤝 Contributing to SmartCity AI Management Platform

Thank you for your interest in contributing! This guide explains everything you need to know to submit a high-quality pull request, follow our coding conventions, and collaborate effectively with the maintainer team.

---

## 📋 Table of Contents

- [Code of Conduct](#code-of-conduct)
- [Ways to Contribute](#ways-to-contribute)
- [Getting Started](#getting-started)
- [Branch Strategy](#branch-strategy)
- [Commit Convention](#commit-convention)
- [Coding Standards — Backend (Python)](#coding-standards--backend-python)
- [Coding Standards — Frontend (TypeScript/React)](#coding-standards--frontendtypescriptreact)
- [Database Migrations](#database-migrations)
- [Testing Requirements](#testing-requirements)
- [Pull Request Process](#pull-request-process)
- [PR Template](#pr-template)
- [Code Review Etiquette](#code-review-etiquette)
- [Issue Labels](#issue-labels)
- [Release Process](#release-process)

---

## 📜 Code of Conduct

By participating in this project you agree to abide by our Code of Conduct:

- **Be respectful.** We welcome contributors of all backgrounds and experience levels.
- **Be constructive.** Criticism should target code, not people.
- **Be patient.** Maintainers are volunteers. Reviews may take a few days.
- **No harassment.** Zero tolerance for discriminatory language, personal attacks, or trolling.

Violations can be reported to the project maintainers. We reserve the right to remove contributors who do not uphold these standards.

---

## 💡 Ways to Contribute

| Type | Description |
|------|-------------|
| 🐛 **Bug Reports** | Open an issue describing the bug with reproduction steps |
| ✨ **Feature Requests** | Open an issue tagged `enhancement` with a clear use case |
| 📖 **Documentation** | Fix typos, improve explanations, add missing docs |
| 🧪 **Tests** | Add missing test coverage for existing functionality |
| ♻️ **Refactoring** | Improve code quality without changing behaviour |
| 🌐 **Translations** | Add or improve language support |
| 🔒 **Security** | Report vulnerabilities via [SECURITY.md](SECURITY.md) — do **not** open a public issue |

---

## 🚀 Getting Started

### 1. Fork & Clone

```bash
# Fork on GitHub, then clone your fork
git clone https://github.com/<your-username>/SmartCity-AI-Management-Platform.git
cd SmartCity-AI-Management-Platform

# Add the upstream remote
git remote add upstream https://github.com/smartcity/ai-platform.git
```

### 2. Set Up Your Development Environment

Follow the **Detailed Installation** section in [README.md](README.md).

### 3. Sync Before Starting Work

```bash
git fetch upstream
git checkout main
git merge upstream/main
```

### 4. Create a Feature Branch

```bash
git checkout -b feat/my-awesome-feature
```

---

## 🌿 Branch Strategy

| Branch prefix | Purpose | Example |
|--------------|---------|---------|
| `feat/` | New feature | `feat/waste-route-optimiser` |
| `fix/` | Bug fix | `fix/jwt-refresh-race-condition` |
| `docs/` | Documentation only | `docs/improve-api-guide` |
| `test/` | Tests only | `test/add-water-anomaly-tests` |
| `refactor/` | Refactoring without behaviour change | `refactor/decouple-notification-service` |
| `chore/` | Dependency updates, CI tweaks | `chore/upgrade-fastapi-0.112` |
| `hotfix/` | Urgent production fix | `hotfix/null-pointer-traffic-endpoint` |

**Rules:**
- Never push directly to `main` or `develop`
- One logical change per branch / PR
- Keep branches short-lived (< 2 weeks ideally)

---

## ✍️ Commit Convention

We use **Conventional Commits** (https://www.conventionalcommits.org/). Every commit message must follow:

```
<type>(<scope>): <short description>

[optional body — explain *why*, not *what*]

[optional footer — BREAKING CHANGE, closes #issue]
```

### Types

| Type | When to use |
|------|------------|
| `feat` | A new feature |
| `fix` | A bug fix |
| `docs` | Documentation changes only |
| `style` | Formatting, missing semicolons (no logic change) |
| `refactor` | Code restructuring without feature/fix |
| `test` | Adding or updating tests |
| `chore` | Build process, dependency updates |
| `perf` | Performance improvement |
| `ci` | CI/CD pipeline changes |
| `revert` | Reverts a previous commit |

### Scopes

Use the module name as scope: `auth`, `traffic`, `waste`, `water`, `energy`, `environment`, `transport`, `emergency`, `citizens`, `ai`, `gis`, `notifications`, `reports`, `admin`, `db`, `frontend`, `docker`, `ci`.

### Examples

```bash
feat(traffic): add real-time congestion heatmap endpoint
fix(auth): prevent JWT refresh token reuse after logout
docs(readme): update quick start installation steps
test(water): add anomaly detection unit tests
refactor(notifications): extract email renderer to dedicated service
chore(deps): upgrade scikit-learn to 1.5.0
perf(energy): add database index on ward_id + recorded_at
ci: add frontend type-check step to workflow
```

### Breaking Changes

```bash
feat(auth)!: switch from session cookies to JWT-only auth

BREAKING CHANGE: Session-based auth is removed. All clients must use Bearer tokens.
Closes #42
```

---

## 🐍 Coding Standards — Backend (Python)

### Tooling

| Tool | Purpose | Config file |
|------|---------|-------------|
| `black` | Code formatting | `pyproject.toml` |
| `isort` | Import sorting | `pyproject.toml` |
| `ruff` | Linting | `pyproject.toml` |
| `mypy` | Static type checking | `mypy.ini` |
| `pytest` | Testing | `pytest.ini` |

### Pre-commit (Recommended)

```bash
pip install pre-commit
pre-commit install
# Now black, isort, ruff, mypy run automatically on git commit
```

### Style Rules

1. **Follow PEP 8** — enforced by `black` (line length: 88 characters)
2. **Type annotations are mandatory** on all public functions and methods
3. **Docstrings** required for all public modules, classes, and functions (Google style)
4. **No bare `except`** — always catch specific exceptions
5. **No `print()` in production code** — use `logging`
6. **Async first** — use `async def` for all route handlers and service methods
7. **Dependency injection** — use FastAPI's `Depends()` for services and DB sessions
8. **Repository pattern** — all DB queries go in `repositories/`, business logic in `services/`

### File Naming

```
app/
├── models/user.py           # SQLAlchemy model
├── schemas/user.py          # Pydantic schema
├── routers/users.py         # FastAPI router
├── services/user_service.py # Business logic
├── repositories/user_repo.py# DB queries
└── ml/models/traffic.py     # ML model class
```

### Example: Well-structured Route Handler

```python
# app/routers/traffic.py

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.security import get_current_user
from app.models.user import User
from app.schemas.traffic import TrafficIncidentCreate, TrafficIncidentResponse
from app.services.traffic_service import TrafficService

router = APIRouter(prefix="/traffic", tags=["Traffic"])


@router.post(
    "/incidents",
    response_model=TrafficIncidentResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a traffic incident",
)
async def create_incident(
    payload: TrafficIncidentCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> TrafficIncidentResponse:
    """Create a new traffic incident record.

    Args:
        payload: Incident details (location, severity, description).
        db: Async database session.
        current_user: Authenticated user from JWT token.

    Returns:
        The created incident with its assigned ID.

    Raises:
        HTTPException 403: If the user lacks traffic officer role.
    """
    service = TrafficService(db)
    return await service.create_incident(payload, created_by=current_user.id)
```

---

## ⚛️ Coding Standards — Frontend (TypeScript/React)

### Tooling

| Tool | Purpose | Config file |
|------|---------|-------------|
| ESLint | Linting | `.eslintrc.json` |
| Prettier | Formatting | `.prettierrc` |
| TypeScript | Type safety | `tsconfig.json` |
| Vitest | Unit testing | `vitest.config.ts` |
| Playwright | E2E testing | `playwright.config.ts` |

### Style Rules

1. **No `any`** — use proper TypeScript types; prefer `unknown` when type is truly unknown
2. **Functional components only** — no class components
3. **Named exports** preferred over default exports (easier to refactor)
4. **Custom hooks** for all non-trivial stateful logic (`use` prefix required)
5. **React Query** for all server state — do not store API data in Zustand
6. **Zustand** only for true global UI state (auth, theme, sidebar open/close)
7. **Props interfaces** defined above the component, named `<ComponentName>Props`
8. **Accessibility** — all interactive elements must have accessible labels

### File Naming

```
src/
├── pages/Traffic/
│   ├── TrafficPage.tsx         # Page component (route target)
│   ├── TrafficPage.test.tsx    # Component tests
│   └── index.ts                # Re-export
├── components/
│   └── IncidentCard/
│       ├── IncidentCard.tsx
│       ├── IncidentCard.test.tsx
│       └── index.ts
├── hooks/
│   └── useTrafficIncidents.ts  # Custom hook wrapping React Query
└── api/
    └── trafficApi.ts           # Axios API client functions
```

### Example: Well-structured Component

```tsx
// src/components/IncidentCard/IncidentCard.tsx

interface IncidentCardProps {
  incidentId: string;
  severity: 'low' | 'medium' | 'high' | 'critical';
  description: string;
  reportedAt: Date;
  onDismiss?: (id: string) => void;
}

export function IncidentCard({
  incidentId,
  severity,
  description,
  reportedAt,
  onDismiss,
}: IncidentCardProps) {
  const handleDismiss = () => onDismiss?.(incidentId);

  return (
    <article
      aria-label={`Traffic incident: ${description}`}
      className={`rounded-lg border p-4 ${severityClass[severity]}`}
    >
      <p className="text-sm font-medium">{description}</p>
      <time dateTime={reportedAt.toISOString()} className="text-xs text-muted-foreground">
        {formatRelativeTime(reportedAt)}
      </time>
      {onDismiss && (
        <button
          onClick={handleDismiss}
          aria-label="Dismiss incident"
          className="ml-auto"
        >
          ✕
        </button>
      )}
    </article>
  );
}
```

---

## 🗄️ Database Migrations

When your change requires a schema modification:

```bash
# 1. Update the SQLAlchemy model in app/models/

# 2. Generate a migration
alembic revision --autogenerate -m "add severity column to traffic incidents"

# 3. Review the generated file in alembic/versions/
# Ensure the upgrade() and downgrade() functions are correct

# 4. Apply locally to test
alembic upgrade head

# 5. Include the migration file in your PR
git add alembic/versions/xxxx_add_severity_column.py
```

**Rules:**
- Every schema change needs a migration
- Migrations must be reversible (implement `downgrade()`)
- Never edit previously merged migration files — create a new one
- Test both `upgrade` and `downgrade` paths before submitting

---

## 🧪 Testing Requirements

### Coverage Targets

| Layer | Minimum Coverage |
|-------|-----------------|
| Service layer | 80% |
| Router handlers | 70% |
| ML model utilities | 60% |
| Frontend components | 65% |
| Frontend hooks | 75% |

### Backend Test Structure

```bash
tests/
├── unit/
│   ├── test_traffic_service.py
│   ├── test_auth_service.py
│   └── test_ml_anomaly.py
├── integration/
│   ├── test_traffic_routes.py
│   └── test_auth_routes.py
├── conftest.py           # Shared fixtures (DB session, test client, user factories)
└── factories.py          # Test data factories
```

### Frontend Test Structure

```bash
src/
├── components/IncidentCard/IncidentCard.test.tsx
├── hooks/__tests__/useTrafficIncidents.test.ts
└── pages/Traffic/__tests__/TrafficPage.test.tsx
```

**Every PR must:**
- Not decrease overall test coverage
- Include tests for new features (happy path + at least one error case)
- Include a regression test for bug fixes

---

## 📬 Pull Request Process

1. **Sync with upstream `main`** before opening a PR:
   ```bash
   git fetch upstream && git rebase upstream/main
   ```

2. **Ensure CI passes:**
   - All tests green
   - No lint errors
   - Type checks pass
   - Build succeeds

3. **Fill out the PR template** completely (see below)

4. **Link related issues:** Use `Closes #<issue-number>` in the PR description

5. **Keep PRs focused:** One logical change per PR. Large PRs will be asked to be split.

6. **Request review** from at least one maintainer

7. **Address review comments** with new commits (do not force-push during review)

8. **Squash and merge** is used by maintainers to keep `main` history clean

---

## 📝 PR Template

When you open a PR, the following template will be pre-filled:

```markdown
## Summary
<!-- One or two sentences describing what this PR does and why -->

## Type of Change
- [ ] 🐛 Bug fix (non-breaking change that fixes an issue)
- [ ] ✨ New feature (non-breaking change that adds functionality)
- [ ] 💥 Breaking change (fix or feature that would cause existing functionality to change)
- [ ] 📖 Documentation update
- [ ] ♻️ Refactor / code improvement
- [ ] 🧪 Tests only

## Related Issues
Closes #<!-- issue number -->

## Changes Made
<!-- Bullet-point list of specific changes -->
- 
- 

## Screenshots / Recordings (if UI change)
<!-- Drag and drop screenshots or screen recordings here -->

## Testing Done
<!-- Describe how you tested this change -->
- [ ] Unit tests added / updated
- [ ] Integration tests added / updated
- [ ] Manually tested in browser

## Checklist
- [ ] My code follows the project coding standards
- [ ] I have run `black`, `isort`, and `ruff` on backend changes
- [ ] I have run `npm run lint` and `npm run type-check` on frontend changes
- [ ] I have added tests that prove my fix/feature works
- [ ] Existing tests still pass (`pytest` / `npm test`)
- [ ] I have updated documentation if necessary
- [ ] I have added a migration for any schema changes
- [ ] I have added an entry to `CHANGELOG.md`
```

---

## 🎨 Code Review Etiquette

### For Authors

- Keep changes small and reviewable (< 400 lines of diff ideally)
- Write a clear PR description — don't make reviewers guess
- Respond to every comment, even if just to acknowledge
- Mark resolved threads as resolved
- Don't take feedback personally

### For Reviewers

- Review within 48–72 hours when possible
- Use GitHub suggestion blocks for small fixes
- Distinguish blocking issues (`[blocking]`) from nitpicks (`[nit]`) and questions (`[question]`)
- Approve explicitly when satisfied — don't just comment
- Be constructive: explain *why* a change is needed, suggest an alternative

---

## 🏷️ Issue Labels

| Label | Description |
|-------|-------------|
| `bug` | Something isn't working |
| `enhancement` | New feature or request |
| `documentation` | Improvements or additions to docs |
| `good first issue` | Good for newcomers |
| `help wanted` | Extra attention is needed |
| `question` | Further information requested |
| `duplicate` | This issue already exists |
| `wontfix` | This will not be worked on |
| `security` | Security-related issue |
| `performance` | Performance improvement |
| `ai/ml` | Related to AI/ML models |
| `frontend` | Frontend/React related |
| `backend` | Backend/FastAPI related |
| `infra` | Docker, CI/CD, deployment |

---

## 🚢 Release Process

1. Maintainer creates a `release/v<X.Y.Z>` branch from `main`
2. Version bumped in `package.json`, `pyproject.toml`, `app/core/config.py`
3. `CHANGELOG.md` updated with the release date
4. PR merged to `main`
5. GitHub Release created with auto-generated notes
6. Docker images tagged and pushed to registry
7. `main` merged back to `develop`

---

Thank you for helping make SmartCity AI Management Platform better! 🌆
