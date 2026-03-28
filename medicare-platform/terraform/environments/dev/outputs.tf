output "namespace_name" {
  description = "Namespace created in dev environment"
  value = module.namespace.namespace_name
}

# Resource quota

output "resource_quota_dev_namespace" {
  description = " resource quota for dev namespace"
  value = module.namespace.resource_quota
}


# Limit_Range

output "limit_range_dev_namespace" {
  description = "LimitRange configuration for dev namespace"
  value       = module.namespace.limit_range
}