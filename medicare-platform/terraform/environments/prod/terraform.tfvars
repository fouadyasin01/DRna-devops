environment = "prod"

labels = {
  project = "medicare"
}

# Resource quota (higher for prod)
memory_quota = "4Gi"
cpu_quota    = "4"
max_pods     = "20"

# LimitRange (slightly higher defaults)
default_cpu            = "500m"
default_memory         = "256Mi"
default_request_cpu    = "200m"
default_request_memory = "128Mi"
max_cpu    = "4"
max_memory = "2Gi"

# RBAC
sa_name   = "medicare-prod-sa"
role_name = "medicare-prod-role"

rules = [
  {
    api_groups = [""]
    resources  = ["pods"]
    verbs      = ["get"]
  }
]