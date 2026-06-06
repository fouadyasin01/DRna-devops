variable "namespace" {
  description = "Namespace where RBAC is applied"
  type        = string
}

variable "service_account_name" {
  description = "ServiceAccount name"
  type        = string
}


variable "role_name" {
  description = "Role name"
  type        = string
}

variable "rules" {
  description = "RBAC rules"
  type = list(object({
    api_groups = list(string)
    resources  = list(string)
    verbs      = list(string)
  }))
}
