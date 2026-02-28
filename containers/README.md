# Containerization (Medicare App)

#  Overview

This project focuses on containerizing the Medicare (OpenEMR) application and progressively enhancing the setup using Docker best practices.

The implementation covers:

- Creating a functional Dockerfile  
- Optimizing the image using multi-stage builds and layer caching  
- Orchestrating multiple services with Docker Compose  
- Configuring persistent storage and secure networking  
- Demonstrating portability across different environments  

Through this process, the project applies key containerization principles including image immutability, environment consistency, reproducible deployments, and production-grade reliability in a healthcare context.

---

# Initial Containerization

## Dockerfile

Location:

`containers/Dockerfile`

Single-stage build based on `python:3.11-slim`.

### Build

```bash
docker build -t medicare-app .
```

### Run

```bash
docker run -d -p 5000:5000 medicare-app
```

Verify:

```bash
docker ps
```

Test:

```bash
curl http://localhost:5000/
```

---

## Execution Evidence

### 1️ Successful Image Build

![Screenshot_27-2-2026_151930_labs iximiuz com](https://github.com/user-attachments/assets/70f51b87-79d4-47db-a5b6-577fbca6fd74)

---

### 2️ Running Container (Status: Up)

![Screenshot_27-2-2026_153122_labs iximiuz com](https://github.com/user-attachments/assets/075faa1a-50be-432a-9e51-5177a5423bc7)

---

### 3️ Application Running

![Screenshot_27-2-2026_153231_labs iximiuz com](https://github.com/user-attachments/assets/62f98d71-e94d-4150-9e23-b0cf516cfe9a)

---

# Production Optimization

## Optimized Dockerfile

Location:

`containers/Dockerfile.optimized`

### Key Improvements

- Multi-stage build (Alpine build stage / Slim runtime stage)  
- Dependency installation isolated from runtime  
- Layer caching via `requirements.txt`  
- Non-root execution (`appuser`)  
- Production-ready WSGI server using Gunicorn  
- Docker HEALTHCHECK  
- Optimized build context using `.dockerignore`  
- Python runtime optimizations:

        ```dockerfile
        ENV PYTHONDONTWRITEBYTECODE=1     PYTHONUNBUFFERED=1
        ```

------

### Health Monitoring

Docker HEALTHCHECK ensures continuous availability monitoring:

```dockerfile
HEALTHCHECK --interval=30s --timeout=5s --retries=3   CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:5000/')" || exit 1
```

> **Note:** The application does not expose a dedicated `/health` endpoint.  
> For this reason, the root (`/`) endpoint is used to verify application availability.  
> In a production environment, it is recommended to implement a lightweight `/health` or `/healthz` endpoint.

---

##  Image Size Comparison

| Version | Image Size |
|----------|------------|
| Initial Build | 84.9 MB |
| Optimized Build | 49.5 MB |
| **Reduction** | **~41%** |

The multi-stage build prevented pip installation layers from inflating the runtime image, resulting in significant size reduction.

---

##  Before & After Optimization Evidence

###  Before Optimization (Single-Stage Build)

![before-optimization](https://github.com/user-attachments/assets/3cbd20f2-af6c-4d6a-b014-e997124da214)

###  After Optimization (Multi-Stage Build)

![after-opt](https://github.com/user-attachments/assets/dbd0eb77-7faf-4a98-9b82-a7ec717ffd60)

---

## Security & Performance Enhancements

- Non-root execution  
- Minimal runtime image  
- Discarded build layers  
- Real-time logging output  
- Smaller deployment footprint  
- Production-ready configuration  

------
## Outcome

The final container:

- Reduced image size by over 40%  
- Improved security posture  
- Improved build efficiency  
- Improved runtime reliability  
- Demonstrates production-grade containerization practices  
