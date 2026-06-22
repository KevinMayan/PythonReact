# CLAUDE.md - Project Template Guidelines

## Project Context

This repository is a reusable full-stack project template built with
FastAPI (Python 3.12) on the backend, React 19 + Vite on the frontend,
and PostgreSQL 16, orchestrated with Docker Compose.

Before implementing new features or modifying existing code:

-   analyze the current project structure;
-   understand existing conventions and patterns;
-   reuse existing abstractions when appropriate;
-   avoid unnecessary architectural changes;
-   preserve consistency with the template.

The existing codebase should be considered the source of truth for
project organization.

## General Development Principles

Prioritize:

-   clean architecture;
-   separation of responsibilities;
-   maintainable code;
-   explicit dependencies;
-   simple solutions over unnecessary complexity.

Avoid:

-   premature abstractions;
-   duplicated logic;
-   tightly coupled modules;
-   unnecessary dependencies.

## Configuration

Configuration must be externalized.

Do not hardcode:

-   credentials;
-   API keys;
-   database URLs;
-   environment-specific settings.

Use environment variables or configuration files.

Sensitive files should not be committed.

## Architecture

Maintain clear boundaries between responsibilities.

The backend follows a strict layered architecture. The actual layer
names used in this template are:

    api/v1/routers  (HTTP — FastAPI route handlers)
           |
    api/v1/schemas  (Pydantic — request/response validation)
           |
    services        (business logic — no HTTP or ORM imports)
           |
    repositories    (data access — SQLAlchemy queries only)
           |
    models          (ORM — SQLAlchemy DeclarativeBase subclasses)
           |
    db              (engine + async session factory)

Data flows between layers as:

-   ORM models live only in repositories and models;
-   DTOs (`dtos/`) carry data from repositories to services;
-   mappers (`mappers/`) convert DTOs to response schemas;
-   schemas are the only types that cross the HTTP boundary.

Business rules must not be mixed with transport, persistence, or
infrastructure concerns.

The frontend talks to the backend exclusively through the Axios
instance in `src/api.js`, which reads `VITE_BASE_URL` at build time.

## Database

All database access uses SQLAlchemy with async sessions (`AsyncSession`).

Rules:

-   all schema changes go through Alembic migrations — never alter
    the schema manually;
-   generate migrations with `alembic revision --autogenerate`;
-   migrations run automatically on container startup (entrypoint.sh);
-   use `db.commit()` and `db.refresh()` in the service layer after
    write operations, not inside repositories;
-   use transactions when a service operation spans multiple writes.

Three PostgreSQL roles are provisioned by `init.sql`:

-   `db_migrator` — schema owner, used by Alembic;
-   `db_rw` — application user (SELECT, INSERT, UPDATE, DELETE);
-   `db_ro` — read-only user.

ORM models must not become external API contracts — use schemas for
that.

## API Development

All routes live under the `/api/v1` prefix. The Swagger UI is
available at `/api/v1/docs`.

For APIs:

-   validate input with Pydantic schemas in `api/v1/schemas/`;
-   return meaningful HTTP status codes (`HTTPException` in services);
-   keep business logic in services, not in routers;
-   register new routers in `src/main.py`.

## Error Handling

Handle expected errors explicitly.

Avoid broad exception handling that hides unexpected failures.

Unexpected errors should remain observable through logs.

## Testing

Tests are integration tests that run against a live backend instance
using `httpx`. There are no mocked database sessions or ORM stubs.

-   `conftest.py` provides an `api_client` fixture (httpx HTTP client);
-   tests call actual HTTP endpoints — the backend must be running;
-   run with `uv run pytest` from `app/backend/`.

Do not introduce unit tests that mock the database or repository
layer. This project deliberately uses integration tests to catch
ORM/migration/schema mismatches.

## Containers and Infrastructure

Docker Compose (`infra/docker/compose.yaml`) defines four services:
`postgres`, `pgadmin`, `backend`, `frontend`. All share `app_net`.

Rules:

-   every service has a health check; dependent services use
    `condition: service_healthy`;
-   env files are read from `infra/docker/env/` — never commit real
    secrets, only `*.example` files;
-   the backend image builds from the repo root so it can copy both
    `app/backend/` and `infra/docker/backend/entrypoint.sh`;
-   the frontend image receives `VITE_BASE_URL` as a Docker build arg
    so the value is baked into the static bundle;
-   both images run as an unprivileged `appuser`.

## Documentation

Keep documentation updated for:

-   architecture changes;
-   setup instructions;
-   environment variables;
-   APIs;
-   important technical decisions.

Explain why decisions were made, not only what was implemented.

## Git Practices

Prefer:

-   meaningful commits;
-   focused changes;
-   descriptive branches.

Do not commit:

-   secrets;
-   local environment files;
-   generated artifacts;
-   unnecessary binaries.

## Dependency Management

**Backend** — use `uv` exclusively. Do not use `pip` directly.

```bash
uv add <package>      # add a runtime dependency
uv add --dev <pkg>    # add a dev dependency
uv sync               # install from lockfile
```

**Frontend** — use `npm`. Do not mix package managers.

Before adding any dependency:

-   verify no existing solution covers the need;
-   consider maintenance impact;
-   avoid unnecessary complexity.

## Final Goal

Build software that is:

-   understandable;
-   maintainable;
-   testable;
-   adaptable;
-   ready to evolve.

Prefer long-term quality over short-term convenience.
