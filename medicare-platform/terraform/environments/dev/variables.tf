
variable "environment" {
  type = string
  default = "dev"
}

variable "labels" {
  type = map(string)
  default = {}
}