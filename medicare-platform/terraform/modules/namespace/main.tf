resource "kubernetes_namespace_v1" "this" {
  metadata {
    name = local.name_prefix

    labels = merge({
      environment = var.environment
      managed-by  = "terraform"
      team        = "platform"
    }, var.labels)
  }
}
