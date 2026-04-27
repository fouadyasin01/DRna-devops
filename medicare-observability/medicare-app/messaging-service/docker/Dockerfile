# --------------------------------------------------
# Stage 1 — Dependency builder
# --------------------------------------------------
FROM python:3.11-alpine@sha256:303398d5c9f110790bce60d64f902e51e1a061e33292985c72bf6cd07960bf09 AS builder

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /opt/medicare

# Install build dependencies only for compiling wheels
RUN apk add --no-cache gcc musl-dev libffi-dev

# Copy requirements first (better layer caching)
COPY app/requirements.txt .

# Install dependencies to user directory
RUN pip install --user --no-cache-dir -r requirements.txt


# --------------------------------------------------
# Stage 2 — Production runtime
# --------------------------------------------------
FROM python:3.11-alpine@sha256:303398d5c9f110790bce60d64f902e51e1a061e33292985c72bf6cd07960bf09

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /opt/medicare

# Update Alpine packages (reduce CVEs)
RUN apk update && apk upgrade

# upgrade pip ecosystem
RUN pip install --no-cache-dir --upgrade pip setuptools wheel

# Create non-root user
RUN adduser -D appuser

# Copy installed dependencies from builder
COPY --from=builder /root/.local /home/appuser/.local

# Ensure binaries installed with pip are available
ENV PATH=/home/appuser/.local/bin:$PATH

# Copy application code 
COPY --chown=appuser:appuser app /opt/medicare/app

# Switch to non-root user
USER appuser

EXPOSE 8080

# Healthcheck
HEALTHCHECK --interval=30s --timeout=5s --retries=3 \
  CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:8080/health')" || exit 1

# Same application entrypoint as original
CMD ["gunicorn", "--bind", "0.0.0.0:8080", "--workers", "1", "app:create_app()"]
