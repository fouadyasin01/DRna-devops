# OpenEMR Ansible Platform

## Overview
This project demonstrates a production-ready Infrastructure as Code (IaC) setup using Ansible to provision, configure, and secure servers for running OpenEMR.

It follows best practices such as role-based architecture, idempotency, and secure secret management using Ansible Vault.

---

## Key Features
- Multi-environment support (dev, staging)
- Role-based architecture (common, docker, mysql, openemr)
- Secure secret management with Ansible Vault
- Idempotent configuration management
- SSH hardening and firewall configuration
- Automated MySQL provisioning

---

## Project Structure
```
openemr-ansible/
├── README.md
├── ansible.cfg
├── inventory.ini
├── playbooks/
│   └── site.yml
├── group_vars/
│   ├── all/
│   │   ├── main.yml
│   │   └── secrets.yml (encrypted)
│   ├── dev.yml
│   └── staging.yml
├── roles/
│   ├── common/
│   ├── docker/
│   ├── mysql/
│   └── openemr/
```

---

## Roles Description

### common
Handles base system configuration:
- Package installation
- User management
- SSH hardening
- Firewall (UFW)

### docker
- Installs Docker
- Ensures service is running
- Configures user permissions

### mysql
- Installs MySQL server
- Creates database
- Creates user and assigns privileges

### openemr
- Creates application directory
- Deploys environment configuration using Jinja2 templates

---

## Security: Ansible Vault

Sensitive data such as database credentials are encrypted using Ansible Vault.

### Example:
```
ansible-vault create group_vars/all/secrets.yml
```

The vault password file is excluded using `.gitignore`.

---

## How to Run

```
ansible-playbook playbooks/site.yml --vault-password-file .vault_pass.txt
```

---

## Idempotency

This project ensures:
- First run → changes applied
- Second run → no changes (idempotent)

---

## Hardcoded Secrets vs Ansible Vault

Hardcoding secrets exposes sensitive data and poses a major security risk, especially in version-controlled environments. In contrast, Ansible Vault encrypts secrets, ensuring they remain protected even when stored in Git repositories.

Using Vault aligns with security best practices and compliance standards such as HIPAA, which require strict handling of sensitive data. It also enables secure collaboration among teams without exposing credentials.

Additionally, Vault supports secret rotation using `ansible-vault rekey`, allowing credentials to be updated without modifying application logic.
