resource "kubernetes_network_policy_v1" "default_deny" {
  count = var.enable_netpol ? 1 : 0

  metadata {
    name      = "${var.namespace}-default-deny"
    namespace = var.namespace
  }

  spec {
    pod_selector {}   # applies to all pods

    policy_types = ["Ingress", "Egress"]
  }
}
