
resource "kubernetes_service_account_v1" "this" {
  metadata {
    name      = var.service_account_name
    namespace = var.namespace

    labels = {
      managed-by = "terraform"
    }
  }
}