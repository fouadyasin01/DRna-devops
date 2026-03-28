output "namespace_name" {
  description = "Namespace created in dev environment"
  value = module.namespace.namespace_name
}

# Resource quota

output "resource_quota_dev_namespace" {
  description = " resource quota for dev namespace"
  value = module.namespace.resource_quota
}
