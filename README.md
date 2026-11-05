# NairaIQ

NairaIQ is a FastAPI backend for Nigerian personal-finance intelligence. It
turns onboarding data into financial profiles, scores, analytics, trends, and
dashboard-ready responses.

## Architecture

```mermaid
flowchart LR
    Client[API Client] --> API[FastAPI API]
    API --> Auth[Auth & Security]
    API --> Domain[Domain Services]
    Domain --> Repositories[Repositories]
    Repositories --> DB[(PostgreSQL)]
    API --> Storage[Supabase Storage]
    Migrations[Alembic Migrations] --> DB
    CI[GitHub Actions] --> Migrations
    CI --> Tests[Pytest]
    Tests --> API
```

### Main layers

- `app/api/v1/` - versioned HTTP endpoints
- `app/domain/` - profiling, scoring, analytics, dashboard, history, and trend logic
- `app/db/` - SQLAlchemy models, sessions, and repositories
- `app/services/` - application services such as authentication
- `app/schemas/` - request and response validation
- `alembic/` - database migrations

## Database ERD

See the [database entity relationship diagram](docs/database-erd.md) for the
tables, keys, and relationships used by the backend.

## Financial Profile Workflow

See the [financial profile generation workflow](docs/financial-profile-workflow.md)
for the profile creation process.

## Run locally

Requirements: Python 3.12+.

```bash
python -m venv .venv
# Linux/macOS
source .venv/bin/activate
# Windows
.venv\Scripts\activate

pip install -r requirements.txt
cp .env.example .env
alembic upgrade head
uvicorn app.main:app --reload
```

Set `DATABASE_URL` and `SECRET_KEY` in `.env`. For local development, the
application defaults to an in-memory SQLite database when no database URL is
provided. Production deployments should use PostgreSQL.

The API is available at `http://localhost:8000`. Interactive documentation is
available at `/docs`, and the health check is at `/health`.

## Test

```bash
python -m pytest -q
```

Every push and pull request runs Alembic migrations and the test suite through
GitHub Actions.

## API areas

- `/api/v1/auth` - registration, login, OAuth, OTP, and current-user access
- `/api/v1/onboarding` - collect financial inputs
- `/api/v1/profile` - manage financial profiles
- `/api/v1/scoring` - calculate financial scores
- `/api/v1/analytics` - financial analytics
- `/api/v1/dashboard` - dashboard summaries and insights
- `/api/v1/history` - historical snapshots
- `/api/v1/trends` - trend analysis
