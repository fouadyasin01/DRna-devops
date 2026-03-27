
module "namespace" {
  
  source = "../../modules/namespace"
  environment = var.environment
  labels = var.labels
  cpu_quota = var.cpu_quota
  memory_quota = var.memory_quota
  max_pods = var.max_pods
}
