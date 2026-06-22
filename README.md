# Python + React Template

A full-stack project template with a FastAPI backend, React frontend, and PostgreSQL database, all orchestrated with Docker Compose.

## Stack

| Layer | Technology |
|---|---|
| Backend | Python 3.12, FastAPI, SQLAlchemy (async), Alembic, uv |
| Frontend | React 19, Vite, Tailwind CSS v4, Axios |
| Database | PostgreSQL 16 |
| Dev tools | pgAdmin, Docker Compose, Dev Container |

## Project Structure

```
.
├── app/
│   ├── backend/
│   │   ├── alembic/              # Migrations
│   │   ├── src/
│   │   │   ├── api/v1/
│   │   │   │   ├── routers/      # HTTP handlers
│   │   │   │   └── schemas/      # Pydantic request/response models
│   │   │   ├── services/         # Business logic
│   │   │   ├── repositories/     # Data access (SQLAlchemy)
│   │   │   ├── models/           # ORM models
│   │   │   ├── mappers/          # Model ↔ DTO ↔ Schema conversions
│   │   │   ├── dtos/             # Internal data transfer objects
│   │   │   ├── core/             # Config, dependencies, security
│   │   │   ├── db/               # Engine and session factory
│   │   │   └── tests/            # Integration tests
│   │   └── pyproject.toml
│   └── frontend/
│       ├── src/
│       │   ├── api.js            # Axios instance
│       │   ├── components/       # React components
│       │   └── App.jsx
│       └── package.json
├── infra/
│   ├── docker/
│   │   ├── compose.yaml
│   │   ├── backend/Dockerfile
│   │   ├── frontend/Dockerfile
│   │   └── env/                  # Environment variable examples
│   └── databases/postgres/
│       ├── init-scripts/init.sql # DB roles and permissions
│       └── postgres.conf
└── docs/
    └── requirements/
```

## Prerequisites

- [Docker](https://docs.docker.com/get-docker/) and Docker Compose

For local development without Docker:

- Python 3.12+ and [uv](https://docs.astral.sh/uv/)
- Node.js 24+

## Quick Start (Docker)

```bash
# Copy example env files (edit passwords before deploying)
cp infra/docker/env/postgres.env.example infra/docker/env/postgres.env
cp infra/docker/env/backend.env.example  infra/docker/env/backend.env
cp infra/docker/env/frontend.env.example infra/docker/env/frontend.env
cp infra/docker/env/pgadmin.env.example  infra/docker/env/pgadmin.env

# Start all services
docker compose -f infra/docker/compose.yaml up --build
```

| Service | URL |
|---|---|
| Frontend | http://localhost:8080 |
| Backend API | http://localhost:8000/api/v1 |
| API Docs (Swagger) | http://localhost:8000/api/v1/docs |
| pgAdmin | http://localhost:5050 |

Migrations run automatically on backend startup via the entrypoint script.

## Local Development

### Backend

```bash
cd app/backend

# Install dependencies
uv sync

# Copy and fill in environment variables
cp .env.example .env

# Run migrations
uv run alembic upgrade head

# Start the dev server
uv run uvicorn src.main:app --reload
```

### Frontend

```bash
cd app/frontend

npm install

# Set the backend URL
echo "VITE_BASE_URL=http://localhost:8000/api/v1" > .env.local

npm run dev
```

## Environment Variables

### Backend (`app/backend/.env`)

| Variable | Description |
|---|---|
| `DATABASE_URL` | Async SQLAlchemy URL (`postgresql+asyncpg://...`) |
| `MIGRATION_DATABASE_URL` | URL used by Alembic (migrator role) |
| `APP_NAME` | Application name shown in Swagger |
| `CORS_ALLOW_ORIGINS` | Allowed origins (JSON list) |

### Frontend (`.env.local` or build arg)

| Variable | Description |
|---|---|
| `VITE_BASE_URL` | Backend base URL (e.g. `http://localhost:8000/api/v1`) |

### PostgreSQL (`infra/docker/env/postgres.env`)

Three database roles are created on first initialization:

| Role | Purpose |
|---|---|
| `db_migrator` | Schema owner — runs DDL (Alembic) |
| `db_rw` | Application user — SELECT, INSERT, UPDATE, DELETE |
| `db_ro` | Read-only user |

## Testing

Tests are integration tests and require the backend to be running.

```bash
cd app/backend
uv run pytest
```

## Migrations

```bash
cd app/backend

# Generate a new migration
uv run alembic revision --autogenerate -m "describe change"

# Apply migrations
uv run alembic upgrade head

# Rollback one step
uv run alembic downgrade -1
```

## Adding a New Resource

Follow the existing `fruit` example:

1. `models/` — add an ORM model extending `Base`
2. `alembic/` — generate a migration
3. `dtos/` — add a DTO
4. `repositories/` — add a repository class
5. `services/` — add service functions
6. `mappers/` — add mapper methods
7. `api/v1/schemas/` — add Pydantic schemas
8. `api/v1/routers/` — add router and register it in `main.py`
