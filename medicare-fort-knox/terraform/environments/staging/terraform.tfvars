environment = "staging"

labels = {
  project = "medicare"
}

# Resource quota

enable_rq = false

memory_quota = "2Gi"
cpu_quota = "2"
max_pods = "10"

# LimitRange

enable_lr = false

# LimitRange
default_cpu            = "500m"
default_memory         = "256Mi"
default_request_cpu    = "100m"
default_request_memory = "128Mi"
max_cpu    = "2"
max_memory = "1Gi"

# RBAC
sa_name   = "medicare-staging-sa"
role_name = "medicare-staging-role"

rules = [
  {
    api_groups = [""]
    resources  = ["pods"]
    verbs      = ["get"]
  }
]

# netpol

enable_netpol = false

#  gateway


enable_gateway = false


enable_vault_security = false