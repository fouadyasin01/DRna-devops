# Containerization --- Medicare App

## Overview

This project demonstrates production-grade containerization of the
Medicare (OpenEMR) application using Docker and Docker Compose.

The implementation includes:

-   Multi-stage Docker build optimization
-   Image size reduction (\~41%)
-   Digest-pinned base images (deterministic builds)
-   Non-root container execution
-   Gunicorn production server
-   Docker HEALTHCHECK
-   Multi-container orchestration (App + MySQL)
-   Named volume for persistent database storage
-   Custom bridge network for service isolation
-   Runtime configuration via `.env`

The objective is to apply container best practices including
immutability, security, reproducibility, and environment consistency.

------------------------------------------------------------------------

## Project Structure

    containers/
    ├── Dockerfile              # Initial single-stage container build
    ├── Dockerfile.optimized    # Production-ready multi-stage build
    ├── compose.yaml            # Multi-container orchestration (App + MySQL)
    ├── app.py                  # Flask application source code
    ├── requirements.txt        # Python dependencies
    ├── README.md               # Containerization documentation

------------------------------------------------------------------------
# Environment Configuration

The application uses environment variables for database connectivity.

## Standalone Execution (docker run)

No `.env` file is required.\
`DB_HOST` defaults to `localhost`, allowing local testing without a
database container.

## Docker Compose Execution

A `.env` file is required when using Docker Compose.

``` env
MYSQL_ROOT_PASSWORD=<your_root_password>
MYSQL_DATABASE=<database_name>
MYSQL_USER=<database_user>
MYSQL_PASSWORD=<database_password>
DB_HOST=db
DB_PORT=3306
```

-   Do **NOT** commit `.env` to version control.
-   Add `.env` to `.gitignore`.
-   `DB_HOST` must be set to `db` (Compose service name).

------------------------------------------------------------------------
# Initial Containerization

## Dockerfile

Location:  
`containers/Dockerfile`

The initial implementation used a single-stage Docker build based on `python:3.11-slim`.

This version focused on:

- Packaging the Flask application into a container
- Installing dependencies via `requirements.txt`
- Exposing port 5000
- Running the application using the Python development server

This stage established a working containerized version of the application before applying production optimizations.

#  Production Docker Image

## Optimized Dockerfile

Location:

containers/Dockerfile.optimized

### Key Improvements

- Alpine builder image for lightweight dependency installation  
- Slim runtime image for stability and reduced attack surface  
- Digest-pinned base images for deterministic builds  
- Clear separation of build and runtime responsibilities  
- Non-root execution (`appuser`) for improved security  
- Gunicorn replacing Flask dev server for production readiness  
- HEALTHCHECK for runtime availability validation  
- Optimized Python runtime configuration:
```dockerfile
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
```
------------------------------------------------------------------------

## Image Size Comparison

| Version | Dockerfile Used | Image Size |
|----------|------------------|------------|
| Initial Build | `containers/Dockerfile` | 84.9 MB |
| Optimized Build | `containers/Dockerfile.optimized` | 49.5 MB |
| **Reduction** | — | **~41%** |

The multi-stage build strategy significantly reduced the final image size by isolating dependency installation in the builder stage and preventing unnecessary layers from inflating the runtime image.

------------------------------------------------------------------------

##  Before & After Optimization Evidence

###  Before Optimization (Single-Stage Build)

![before-optimization](https://github.com/user-attachments/assets/3cbd20f2-af6c-4d6a-b014-e997124da214)

###  After Optimization (Multi-Stage Build)

![after-opt](https://github.com/user-attachments/assets/dbd0eb77-7faf-4a98-9b82-a7ec717ffd60)

------------------------------------------------------------------------

#  Image Build Evidence

Build command:

``` bash
docker build -t medicare-app -f Dockerfile.optimized .
```

Verification:
``` bash
docker images
```

![docker-images](https://github.com/user-attachments/assets/08000585-593e-40b1-9fb1-748304a816ee)

------------------------------------------------------------------------

#  Running Container Evidence

Start container:

``` bash
docker run -d --name medicare-app -p 5000:5000 medicare-app
```
Verification:

``` bash
docker ps
```
Running Application:

``` bash
curl http://localhost:5000/
```

![medicare-app](https://github.com/user-attachments/assets/9e10341d-cea6-47c2-9822-b68a73cf1261)

------------------------------------------------------------------------

# Multi-Container Setup (Docker Compose)

Location:

containers/compose.yaml

### Application Service

-   Built from optimized Dockerfile
-   Exposes port 5000
-   Reads configuration from `.env`
-   Connected to custom network

### Database Service

-   MySQL 8.0
-   Initialized via `init-db/`
-   Uses named volume
-   Connected to custom network

------------------------------------------------------------------------

#  Persistence (Named Volume)

Named volume:

volumes: mysql-data:

Mounted to:

/var/lib/mysql

Ensures:
-   Data survives container restarts
-   Containers can be recreated without data loss
-   Storage lifecycle decoupled from app lifecycle

------------------------------------------------------------------------

#  Custom Network

networks: medicare-network: driver: bridge

Benefits:
-   Service isolation
-   Internal DNS resolution (`db` hostname)
-   Secure inter-container communication
-   Database not exposed to host

------------------------------------------------------------------------

# Health Monitoring

Docker HEALTHCHECK:

HEALTHCHECK --interval=30s --timeout=5s --retries=3 CMD python -c
"import urllib.request;
urllib.request.urlopen('http://localhost:5000/health')" \|\| exit 1

The `/health` endpoint validates:

-   Application availability
-   Database connectivity

------------------------------------------------------------------------

## Compose Deployment

<img width="580" height="440" alt="docker-compose-up-1" src="https://github.com/user-attachments/assets/742b74f8-de04-489d-ab52-124e38fd019e" />

------------------------------------------------------------------------
## Data Persistence Test

1. Load environment variables into the current shell session  
2. Log in to the MySQL container  
3. Insert a test record into the `patients` table  
4. Stop the containers  
5. Restart the containers  
6. Log back into the MySQL container  
7. Verify that the record still exists

![testing db-persis 1](https://github.com/user-attachments/assets/49187890-6353-4dc3-8aa8-cc6a4527601a)

![docker db persist 2](https://github.com/user-attachments/assets/95b26111-5e51-4cee-89c9-a73b9aaca4da)

------------------------------------------------------------------------

## Network Inspection

![netwrok](https://github.com/user-attachments/assets/1b7b5128-af6b-4d3b-98f4-1a2ee4bf6ce1)

------------------------------------------------------------------------

# Security & Production Characteristics

-   Digest-pinned base images
-   Non-root container execution
-   Runtime secret injection
-   Persistent database storage
-   Network isolation
-   Reduced attack surface
-   Reproducible builds

------------------------------------------------------------------------

#  Outcome

The final architecture:

-   Runs consistently across environments\
-   Reduces image size by over 40%\
-   Ensures database persistence\
-   Secures container networking\
-   Demonstrates production-grade containerization practices
