output "namespace_name" {
  description = "Namespace created in dev environment"
  value = module.namespace.namespace-name
}


output "resource_quota_name" {
  description = "total resourcequota for dev namespace"
  value = module.namespace.resource_quota_name
}