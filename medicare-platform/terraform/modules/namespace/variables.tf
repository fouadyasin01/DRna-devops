
variable "environment" {
  description = "Environment label (dev, staging, prod)"
  type        = string
}


variable "labels" {
  description = "Additional labels for the namespace"
  type        = map(string)
  default     = {}
}

variable "cpu_quota" {
  description = "cpu quota for the namespace"
  type = string
}

variable "memory_quota" {
  description = "memory quota for the namespace"
  type = string
}

variable "max_pods" {
  description = "max pods allowed within the namespace"
  type = string
}
