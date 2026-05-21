output "gateway_http_nodeport" {
  value = try(
    [
      for p in data.kubernetes_service.gateway.spec[0].port :
      p.node_port if p.name == "http"
    ][0],
    null
  )
}