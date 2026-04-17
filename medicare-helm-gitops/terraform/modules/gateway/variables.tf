


variable "enable_gateway" {
  type    = bool
  default = true
}

locals {
  gateway_name = "medicare-gateway"
  gateway_namespace = "nginx-gateway"
}