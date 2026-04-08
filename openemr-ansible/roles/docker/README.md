# Docker Role

## Description
The `docker` role installs and configures Docker as the container runtime for the platform.

---

## Responsibilities

- Install Docker package
- Ensure Docker service is running and enabled
- Create docker group (if not exists)
- Add devops user to docker group

---

## Variables

| Variable | Description | Default |
|----------|------------|--------|
| docker_package | Docker package name | docker.io |
| devops_user | User to grant Docker access | devops |

---

## Notes

- Enables non-root Docker usage
- Idempotent configuration