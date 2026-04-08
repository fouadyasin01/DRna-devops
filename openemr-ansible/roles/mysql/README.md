# MySQL Role

## Description
The `mysql` role installs and configures the MySQL database required for OpenEMR.

---

## Responsibilities

- Install MySQL server
- Ensure MySQL service is running
- Install Python MySQL dependency (PyMySQL)
- Create database
- Create database user
- Assign privileges to the user

---

## Variables

| Variable | Description |
|----------|------------|
| mysql_package | MySQL package name |
| db_name | Database name |
| db_user | Database username (from Vault) |
| db_password | Database password (from Vault) |

---

## Security

- Uses Ansible Vault for database credentials
- Restricts DB user access to localhost

---

## Notes

- Uses unix socket authentication for root access
- Fully idempotent