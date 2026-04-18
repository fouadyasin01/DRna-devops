# OpenEMR Role

## Description
The `openemr` role prepares the application environment by creating required directories and deploying configuration files.

---

## Responsibilities

- Create application directory
- Set proper ownership and permissions
- Deploy environment configuration file using Jinja2 template

---

## Variables

| Variable | Description |
|----------|------------|
| openemr_dir | Application directory path |
| openemr_env | Environment (dev, staging) |
| db_host | Database host |
| db_name | Database name |
| db_user | Database user |
| db_password | Database password |

---

## Templates

- `app.env.j2`: Generates environment configuration file

---

## Notes

- Integrates with MySQL role
- Uses variables from group_vars and Vault
- Idempotent configuration