# MediCare+ Messaging Service - Basic Dockerfile
# TODO: Harden this Dockerfile for production use

FROM python:3.11-slim

WORKDIR /opt/medicare

COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app /opt/medicare/app
EXPOSE 8080

CMD ["gunicorn", "--bind", "0.0.0.0:8080", "--workers", "2", "app:create_app()"]
