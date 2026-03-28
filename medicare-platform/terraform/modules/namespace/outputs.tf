output "namespace_name" {
  description = "created namespace name"
  value = kubernetes_namespace_v1.this.metadata[0].name
}



output "resource_quota_name" {
  description = "created resource quota"
  value = kubernetes_resource_quota_v1.this.metadata[0].name
}
