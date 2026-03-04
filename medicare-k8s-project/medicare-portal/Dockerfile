
# --------------------------------------------------
# Stage 1 — Install dependencies
# --------------------------------------------------
# Use a lightweight builder image to install Python
# dependencies separately from the runtime image.

FROM python:3.11-alpine@sha256:303398d5c9f110790bce60d64f902e51e1a061e33292985c72bf6cd07960bf09 AS builder


ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# Copy dependency file first for better layer caching
COPY requirements.txt .

# Install dependencies into user-local directory
RUN pip install --user --no-cache-dir -r requirements.txt


# --------------------------------------------------
# Stage 2 — Production runtime
# --------------------------------------------------
# Start from a clean and minimal runtime image.

FROM python:3.11-slim@sha256:c8271b1f627d0068857dce5b53e14a9558603b527e46f1f901722f935b786a39


ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# Create non-root user for secure execution and Give it ownership of the app directory
RUN useradd -m appuser && \
    chown -R appuser:appuser /app

# Copy installed dependencies from builder
COPY --from=builder /root/.local /home/appuser/.local

# Copy app code with proper runtime ownership
COPY --chown=appuser:appuser app.py .

# Make gunicorn available
ENV PATH=/home/appuser/.local/bin:$PATH

USER appuser

EXPOSE 5000

# Basic container health check
HEALTHCHECK --interval=30s --timeout=5s --retries=3 \
  CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:5000/health')" || exit 1

# Start application with Gunicorn
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "app:app"]

