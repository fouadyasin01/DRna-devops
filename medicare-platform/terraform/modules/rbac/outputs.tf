output "rbac" {
  description = "RBAC resources created for the namespace"

  value = {
    service_account = {
      name      = kubernetes_service_account_v1.this.metadata[0].name
      namespace = kubernetes_service_account_v1.this.metadata[0].namespace
    }

    role = {
      name  = kubernetes_role_v1.this.metadata[0].name
      rules = var.rules
    }

    role_binding = {
      name = kubernetes_role_binding_v1.this.metadata[0].name
    }
  }
}