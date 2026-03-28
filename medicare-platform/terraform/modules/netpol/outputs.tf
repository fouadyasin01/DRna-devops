
output "default_deny_policy_name" {
  description = "Default deny NetworkPolicy name"
  value       = kubernetes_network_policy_v1.default_deny.metadata[0].name
}