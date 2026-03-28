
module "namespace" {
  
  source = "../../modules/namespace"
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
  source = "../../modules/rbac"

  namespace            = module.namespace.namespace_name
  service_account_name = var.sa_name
  role_name = var.role_name
  rules = var.rules
}

module "network_policy" {
  source = "../../modules/network-policy"

  namespace = module.namespace.namespace_name
}