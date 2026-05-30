FROM mcr.microsoft.com/devcontainers/python:3.12

# Install postgresql-client for psql command
RUN apt-get update && apt-get install -y postgresql-client && rm -rf /var/lib/apt/lists/*

# Install uv (Python package manager)
COPY --from=ghcr.io/astral-sh/uv:latest /uv /usr/local/bin/uv

WORKDIR /workspace

# Copy dependency files and install dependencies
COPY pyproject.toml .
RUN uv sync --no-dev
