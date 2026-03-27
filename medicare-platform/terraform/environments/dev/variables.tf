
variable "environment" {
  type = string
  default = "dev"
}

variable "labels" {
  type = map(string)
  default = {}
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
