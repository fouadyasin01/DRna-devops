# ========================================
# Vault Policy for External Secrets Operator
# ========================================
#
# This policy allows the External Secrets
# Operator (ESO) to retrieve secrets from:
#
# - secret/data/medicare/*
# - secret/data/monitoring/*
#
# ESO synchronizes Vault secrets into
# Kubernetes Secrets dynamically.
#
# This removes hardcoded credentials from
# Kubernetes manifests and application code.
#

resource "vault_policy" "eso_policy" {

  name = "eso-policy"

  policy = <<EOT
path "secret/data/medicare/*" {
  capabilities = ["read"]
}

path "secret/data/monitoring/*" {
  capabilities = ["read"]
}
EOT
}

# ========================================
# Vault Policy for Medicare Applications
# ========================================
#
# This policy allows Medicare workloads
# to retrieve database credentials stored
# in Vault under:
#
# - secret/data/medicare/dev/mysql
# - secret/data/medicare/staging/mysql
# - secret/data/medicare/prod/mysql
#
# The policy is shared by:
#
# - medicare-portal
# - medicare-messaging
#
# across all environments.
#
# This demonstrates centralized secret
# management and least-privilege access.
#

resource "vault_policy" "medicare_app_policy" {

  name = "medicare-app-policy"

  policy = <<EOT
path "secret/data/medicare/*" {
  capabilities = ["read"]
}
EOT
}

# ========================================
# Kubernetes Authentication Role for ESO
# ========================================
#
# This role binds the Kubernetes
# ServiceAccount:
#
#   vault-auth
#
# in namespace:
#
#   external-secrets
#
# to the Vault policy:
#
#   eso-policy
#
# When ESO authenticates using Kubernetes
# auth, Vault issues a token containing
# only the permissions defined in the
# attached policy.
#

resource "vault_kubernetes_auth_backend_role" "eso_role" {

  backend   = "kubernetes"
  role_name = "eso-role"

  bound_service_account_names = [
    "vault-auth"
  ]

  bound_service_account_namespaces = [
    "external-secrets"
  ]

  token_policies = [
    vault_policy.eso_policy.name
  ]

  token_ttl = 3600
}