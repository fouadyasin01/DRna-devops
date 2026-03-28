output "namespace_name" {
  description = "created namespace name"
  value = kubernetes_namespace_v1.this.metadata[0].name
}

# Resource quota



output "resource_quota" {
  value = {
    name      = kubernetes_resource_quota_v1.this.metadata[0].name
    cpu       = kubernetes_resource_quota_v1.this.spec[0].hard["limits.cpu"]
    memory    = kubernetes_resource_quota_v1.this.spec[0].hard["limits.memory"]
    max_pods  = kubernetes_resource_quota_v1.this.spec[0].hard["pods"]
  }
}

output "limit_range" {
  description = "LimitRange configuration for the namespace"

  value = {
    name = kubernetes_limit_range_v1.this.metadata[0].name

    container_default_limits = {
      cpu    = kubernetes_limit_range_v1.this.spec[0].limit[0].default["cpu"]
      memory = kubernetes_limit_range_v1.this.spec[0].limit[0].default["memory"]
    }

    container_default_requests = {
      cpu    = kubernetes_limit_range_v1.this.spec[0].limit[0].default_request["cpu"]
      memory = kubernetes_limit_range_v1.this.spec[0].limit[0].default_request["memory"]
    }

    container_max_limits = {
      cpu    = kubernetes_limit_range_v1.this.spec[0].limit[0].max["cpu"]
      memory = kubernetes_limit_range_v1.this.spec[0].limit[0].max["memory"]
    }
  }
}