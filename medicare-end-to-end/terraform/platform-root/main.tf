module "aks" {

  count = var.create_aks ? 1 : 0

  source = "../modules/aks"

  cluster_name        = var.cluster_name
  resource_group_name = var.resource_group_name
  location            = var.location

  node_count = var.node_count
  vm_size    = var.vm_size

  environment = var.environment
}
