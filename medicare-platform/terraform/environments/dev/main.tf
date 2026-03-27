
module "namespace" {
  
  source = "../../modules/namespace"
  environment = var.environment
  labels = var.labels
}