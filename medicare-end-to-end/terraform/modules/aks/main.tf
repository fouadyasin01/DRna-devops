resource "azurerm_resource_group" "this" {

  name     = var.resource_group_name
  location = var.location
}

resource "azurerm_kubernetes_cluster" "this" {

  name                = var.cluster_name
  location            = azurerm_resource_group.this.location

  resource_group_name = azurerm_resource_group.this.name

  dns_prefix = var.cluster_name

  default_node_pool {

    name       = "system"

    vm_size    = var.vm_size

    node_count = var.node_count

    temporary_name_for_rotation = "systemtmp"

    auto_scaling_enabled = true

    min_count = 1
    max_count = 3
  }

  identity {
    type = "SystemAssigned"
  }

  tags = {
    environment = var.environment
  }
}