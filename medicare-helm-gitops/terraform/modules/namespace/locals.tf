locals {
  project_name = "medicare"
  env          = var.environment
  name_prefix  = "${local.project_name}-${local.env}"
}
