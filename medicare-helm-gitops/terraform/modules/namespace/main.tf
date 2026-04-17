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
  count = var.enable_rq ? 1 : 0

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


resource "kubernetes_limit_range_v1" "this" {
  count = var.enable_lr ? 1 : 0

  metadata {
    name = "${local.name_prefix}-limits"
    namespace = kubernetes_namespace_v1.this.metadata[0].name
  }

  spec {
    limit {
      type = "Container"

      default = {
        cpu    = var.default_cpu
        memory = var.default_memory
      }

      default_request = {
        cpu    = var.default_request_cpu
        memory = var.default_request_memory
      }

      max = {
        cpu    = var.max_cpu
        memory = var.max_memory
      }
    }
  }
}
