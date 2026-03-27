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
resource "kubernetes_resource_quota_v1" "this" {
  metadata {
    name = "${local.name_prefix}-rq"
    namespace = kubernetes_namespace_v1.this.metadata[0].name
  }
  spec {
    hard = {
      "limits.cpu" = var.cpu_quota
      "limits.memory" = var.memory_quota
      pods = var.max_pods
    }
  }
}