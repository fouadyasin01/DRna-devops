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