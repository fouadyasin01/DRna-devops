# ========================================
# AKS Platform Variables
# ========================================

variable "create_aks" {
  type    = bool
  default = false
}

variable "cluster_name" {
  type    = string
  default = null
}

variable "resource_group_name" {
  type    = string
  default = null
}

variable "location" {
  type    = string
  default = null
}

variable "node_count" {
  type    = number
  default = 1
}

variable "vm_size" {
  type    = string
  default = "Standard_B2s"
}

variable "environment" {
  type    = string
  default = "dev"
}