
variable "environment" {
  description = "Environment label (dev, staging, prod)"
  type        = string
}


variable "labels" {
  description = "Additional labels for the namespace"
  type        = map(string)
  default     = {}
}
# Resource quotas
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

# LimitRange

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

variable "enable_rq" {
  type = bool
}

variable "enable_lr" {
  type = bool
}
