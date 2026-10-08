# --------------------------------------------------
# Stage 1 — Dependency builder
# --------------------------------------------------
FROM python:3.11-alpine@sha256:303398d5c9f110790bce60d64f902e51e1a061e33292985c72bf6cd07960bf09 AS builder

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# Install minimal build dependencies (only needed for compiling wheels)
RUN apk add --no-cache gcc musl-dev libffi-dev

# Copy dependency file first to leverage Docker cache
COPY requirements.txt .

# Install Python dependencies in user-local directory
RUN pip install --user --no-cache-dir -r requirements.txt


# --------------------------------------------------
# Stage 2 — Production runtime (hardened)
# --------------------------------------------------
FROM python:3.11-alpine@sha256:303398d5c9f110790bce60d64f902e51e1a061e33292985c72bf6cd07960bf09

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app


# upgrade alpine packages (fix zlib CVE)
RUN apk update && apk upgrade

# upgrade pip ecosystem
RUN pip install --no-cache-dir --upgrade pip setuptools wheel

# Create non-root user
RUN adduser -D appuser

# Copy installed dependencies from builder
COPY --from=builder /root/.local /home/appuser/.local

# Copy application code
COPY --chown=appuser:appuser app.py .

# Ensure installed binaries are available
ENV PATH=/home/appuser/.local/bin:$PATH

# Run container as non-root user
USER appuser

EXPOSE 5000

# Container healthcheck
HEALTHCHECK --interval=30s --timeout=5s --retries=3 \
  CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:5000/health')" || exit 1

# Start application with Gunicorn
CMD ["gunicorn","--bind","0.0.0.0:5000","--workers","2","--access-logfile","-","--error-logfile","-","--log-level","info","--capture-output","--graceful-timeout","30","app:app"]
