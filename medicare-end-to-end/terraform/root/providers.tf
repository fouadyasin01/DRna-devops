terraform {
  required_version = ">= 1.0"

  backend "local" {}

  required_providers {

    kubernetes = {
      source  = "hashicorp/kubernetes"
      version = "~> 2.23"
    }

    vault = {
      source  = "hashicorp/vault"
      version = "~> 4.0"
    }
  }
}

provider "kubernetes" {
  config_path = "~/.kube/config"
}

# ========================================
# Vault Provider Configuration
# ========================================
#
# Terraform uses this provider to manage:
#
# - Vault policies
# - Kubernetes auth roles
# - security access configuration
#
# In this lab environment Vault runs in
# development mode using the root token.
#

provider "vault" {
  address = "http://51.103.24.229:31018"
  token   = "root"
}