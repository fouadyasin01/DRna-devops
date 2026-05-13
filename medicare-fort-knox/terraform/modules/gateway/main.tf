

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
}