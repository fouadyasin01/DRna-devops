
module "namespace" {
  
  source = "../modules/namespace"
  enable_rq = var.enable_rq
  enable_lr = var.enable_lr
  environment = var.environment
  labels = var.labels
  cpu_quota = var.cpu_quota
  memory_quota = var.memory_quota
  max_pods = var.max_pods
  default_cpu = var.default_cpu
  default_memory = var.default_memory
  default_request_cpu = var.default_request_cpu
  default_request_memory = var.default_request_memory
  max_cpu = var.max_cpu
  max_memory = var.max_memory
}

module "rbac" {
  source = "../modules/rbac"

  namespace            = module.namespace.namespace_name
  service_account_name = var.sa_name
  role_name = var.role_name
  rules = var.rules
}

module "network_policy" {
  source = "../modules/netpol"

  namespace = module.namespace.namespace_name
  enable_netpol = var.enable_gateway
}

module "gateway" {
  source = "../modules/gateway"
  enable_gateway      = var.environment == "dev"
}


module "vault_security" {

  count  = var.enable_vault_security ? 1 : 0

  source = "../modules/vault-security"
}

data "kubernetes_service" "gateway" {
  metadata {
    name      = "nginx-gateway"
    namespace = "nginx-gateway"
  }
}
