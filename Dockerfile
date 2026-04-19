# Stage 1: Build dependencies
FROM python:3.14-alpine AS builder
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

# Set working directory and copy dependency files
WORKDIR /app
COPY pyproject.toml uv.lock ./

# Install dependencies into a virtual environment
RUN uv sync

# Stage 2: Final runtime image
FROM python:3.14-alpine
WORKDIR /app

# Copy the pre-built environment and application code
COPY --from=builder /app/.venv /app/.venv
COPY ./src .
RUN ls -a

# Use the virtual environment by default
ENV PATH="/app/.venv/bin:$PATH"
CMD ["python", "main.py"]
