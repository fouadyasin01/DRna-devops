
variable "environment" {
  type = string
  default = "dev"
}

variable "labels" {
  type = map(string)
  default = {}
}

# Resource quota

variable "enable_rq" {
  type = bool
}

variable "cpu_quota" {
  description = "cpu quota for the dev namespace"
  type = string
}

variable "memory_quota" {
  description = "memory quota for the dev namespace"
  type = string
}

variable "max_pods" {
  description = "max pods allowed within the dev namespace"
  type = string
}

# LimitRange


variable "enable_lr" {
  type = bool
}


variable "default_cpu" {
  description = "Default CPU limit per container"
  type        = string
}

variable "default_memory" {
  description = "Default memory limit per container"
  type        = string
}

variable "default_request_cpu" {
  description = "Default CPU request per container"
  type        = string
}

variable "default_request_memory" {
  description = "Default memory request per container"
  type        = string
}

variable "max_cpu" {
  description = "Max CPU per container"
  type        = string
}

variable "max_memory" {
  description = "Max memory per container"
  type        = string
}

# RBAC

variable "sa_name" {
  description = "service account name"
  type = string
}

variable "role_name" {
  type = string
}

variable "rules" {
  type = list(object({
    api_groups = list(string)
    resources  = list(string)
    verbs      = list(string)
  }))
}


# netpol

variable "enable_netpol" {
  type    = bool
  default = false
}

#  gateway


variable "enable_gateway" {
  type    = bool
  default = true
}


variable "enable_vault_security" {
  description = "Enable shared Vault security resources"
  type        = bool
  default     = false
}