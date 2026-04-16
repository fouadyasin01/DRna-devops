##################################
# Namespace
##################################

resource "kubernetes_namespace" "gateway_ns" {
  count = var.enable_gateway ? 1 : 0

  metadata {
    name = local.gateway_namespace
  }
}



##################################
# Gateway
##################################

resource "kubernetes_manifest" "gateway" {
  count = var.enable_gateway ? 1 : 0

  manifest = {
    apiVersion = "gateway.networking.k8s.io/v1"
    kind       = "Gateway"

    metadata = {
      name      = local.gateway_name
      namespace = local.gateway_namespace
      labels = {
        app = "gateway"
      }
    }

    spec = {
      gatewayClassName = "nginx"

      listeners = [
        {
          name     = "http"
          protocol = "HTTP"
          port     = 80

          allowedRoutes = {
            namespaces = {
              from = "All"
            }
          }
        }
      ]
    }
  }

  depends_on = [
    kubernetes_namespace.gateway_ns
  ]
}