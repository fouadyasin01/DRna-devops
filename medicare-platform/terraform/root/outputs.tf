# Namespace

output "namespace_name" {
  description = "Name of the created namespace"
  value       = module.namespace.namespace_name
}

# Resource quota

output "resource_quota" {
  description = "Resource quota configuration for the namespace"
  value       = module.namespace.resource_quota
}

# LimitRange

output "limit_range" {
  description = "LimitRange configuration for the namespace"
  value       = module.namespace.limit_range
}

# RBAC

output "rbac" {
  description = "RBAC configuration for the namespace"
  value       = module.rbac.rbac
}

# NetworkPolicy

output "network_policy" {
  description = "NetworkPolicy configuration for the namespace"
  value = {
    default_deny = module.network_policy.default_deny_policy_name
  }
}