FROM python:3.12-slim

# Upgrade packages.
RUN apt update && apt upgrade -y

# Install curl.
RUN apt install curl -y

# Install uv.
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

# Set workdir.
WORKDIR /app

# Copy the dependency files.
COPY app/backend/pyproject.toml app/backend/uv.lock ./

# Install the application dependencies.

RUN uv sync --frozen --no-cache

# Copy the entrypoint script into the container.
COPY infra/docker/backend/entrypoint.sh /scripts/entrypoint.sh

# Copy the application into the container.
COPY app/backend/  ./

# Create unprivileged user.
RUN useradd -m appuser 

# Give permission to the unprivileged user.
RUN chown -R appuser:appuser /app /scripts

# Set user as default.
USER appuser

# Give execution permission to the entrypoint script. 
RUN chmod +x /scripts/entrypoint.sh

# expose ports.
EXPOSE 8000

# Run entrypoint script.
ENTRYPOINT ["/scripts/entrypoint.sh"]

# Run the application.
CMD ["uv", "run", "gunicorn", "src.main:app", "--workers", "4", "--worker-class", "uvicorn.workers.UvicornWorker", "--bind", "0.0.0.0:8000", "--worker-connections", "1000"]
