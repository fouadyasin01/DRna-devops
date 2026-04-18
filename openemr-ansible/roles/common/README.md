# Common Role

## Description
The `common` role configures the base system settings required for all servers. It ensures the system is secure, properly configured, and ready for application deployment.

---

## Responsibilities

- Install essential system packages
- Create and configure the devops user
- Apply SSH hardening (disable root login, disable password authentication)
- Configure SSH port
- Enable and configure UFW firewall

---

## Variables

| Variable | Description | Default |
|----------|------------|--------|
| devops_user | User for administration and deployments | devops |
| ssh_port | SSH port configuration | 22 |

---

## Security Considerations

- Root login is disabled
- Password authentication is disabled
- Only SSH port is allowed through firewall

---

## Notes

This role is designed to be idempotent and safe to run multiple times without side effects.