# --------------------------------------------------
# Stage 1 — Dependency builder
# --------------------------------------------------
FROM python:3.12-alpine AS builder

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# Install minimal build dependencies
RUN apk add --no-cache \
    gcc \
    musl-dev \
    libffi-dev

# Copy dependency file first for Docker cache optimization
COPY requirements.txt .

# Install dependencies in user-local directory
RUN pip install --user --no-cache-dir -r requirements.txt


# --------------------------------------------------
# Stage 2 — Hardened production runtime
# --------------------------------------------------
FROM python:3.12-alpine

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# Update Alpine packages
RUN apk update && apk upgrade

# Upgrade pip ecosystem
RUN pip install --no-cache-dir --upgrade \
    pip \
    setuptools \
    wheel

# Create non-root runtime user
RUN adduser -D appuser

# Copy installed Python dependencies
COPY --from=builder /root/.local /home/appuser/.local

# Copy application source
COPY --chown=appuser:appuser . .

# Ensure installed binaries are available
ENV PATH=/home/appuser/.local/bin:$PATH

# Switch to non-root user
USER appuser

EXPOSE 8000

# Container healthcheck
HEALTHCHECK --interval=30s --timeout=5s --retries=3 \
  CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:8000/health')" || exit 1

# Start FastAPI application
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
