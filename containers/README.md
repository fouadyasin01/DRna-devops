# Week 3 -- Containerization (Medicare App)

## 🎯 Overall Objective

The goal of this week is to containerize the Medicare (OpenEMR)
application and progressively enhance the setup using Docker best
practices.

This includes:

-   Creating a functional Dockerfile
-   Optimizing the image using multi-stage builds and caching
-   Orchestrating multiple services using Docker Compose
-   Configuring persistent storage and secure networking
-   Demonstrating portability across environments

By completing these tasks, the objective is to understand
containerization principles, image immutability, environment
consistency, and reproducible deployments in a healthcare context.

------------------------------------------------------------------------

## Task 1 -- Basic Dockerfile

###  Task Objective

Create a basic Dockerfile to containerize the Medicare (OpenEMR) Python
application. The focus is on understanding Dockerfile syntax, build
layers, and running containers successfully.

------------------------------------------------------------------------
##  Dockerfile

The Dockerfile used for this task can be found here:

`containers/Dockerfile`

##  Explanation of Dockerfile Instructions

###  FROM python:3.11-slim

Defines the base image providing a lightweight Python runtime
environment.

###  WORKDIR /app

Sets the working directory inside the container. All subsequent
instructions execute from this directory.

###  COPY requirements.txt .

Copies the dependency file before installing dependencies to optimize
Docker layer caching.

###  RUN pip install --no-cache-dir -r requirements.txt

Installs required Python packages while preventing cache storage to
reduce image size.

###  COPY app.py .

Copies the application source code into the container.

###  EXPOSE 5000

Documents that the application runs on port 5000.

###  CMD \["python", "app.py"\]

Defines the default command that runs when the container starts.

------------------------------------------------------------------------

##  Build

Build the Docker image:

``` bash
docker build -t medicare-app .
```

###  Image ID

IMAGE ID: `8bcbe0c3509d`

------------------------------------------------------------------------

##  Run

Start the container:

``` bash
docker run -d -p 5000:5000 medicare-app
```

Verify the container is running:

``` bash
docker ps
```

Test application availability:

``` bash
curl http://localhost:5000/
```

------------------------------------------------------------------------

##  Execution Evidence

### 1️ Successful Image Build

![Screenshot_27-2-2026_151930_labs iximiuz com](https://github.com/user-attachments/assets/70f51b87-79d4-47db-a5b6-577fbca6fd74)

------------------------------------------------------------------------

### 2️⃣ Running Container (Status: Up)

![Screenshot_27-2-2026_153122_labs iximiuz com](https://github.com/user-attachments/assets/075faa1a-50be-432a-9e51-5177a5423bc7)

------------------------------------------------------------------------

### 3️⃣ Application Running

![Screenshot_27-2-2026_153231_labs iximiuz com](https://github.com/user-attachments/assets/62f98d71-e94d-4150-9e23-b0cf516cfe9a)

------------------------------------------------------------------------
