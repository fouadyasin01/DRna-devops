resource "kubernetes_network_policy_v1" "default_deny" {
  metadata {
    name      = "${var.namespace}-default-deny"
    namespace = var.namespace
  }

  spec {
    pod_selector {}   # applies to all pods

    policy_types = ["Ingress", "Egress"]
  }
}