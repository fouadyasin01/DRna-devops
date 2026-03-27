
variable "environment" {
  description = "Environment label (dev, staging, prod)"
  type        = string
}


variable "labels" {
  description = "Additional labels for the namespace"
  type        = map(string)
  default     = {}
}
