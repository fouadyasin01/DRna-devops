
environment    = "dev"

labels = {
  project =  "medicare"
}

# Resource quota

memory_quota = "2Gi"
cpu_quota = "2"
max_pods = "15"

# LimitRange

default_cpu = "500m"
default_memory = "256Mi"
default_request_cpu = "100m"
default_request_memory = "128Mi"
max_cpu = "2"
max_memory = "1Gi"

# RBAC

sa_name = "medicare-dev-sa"

role_name = "medicare-dev-role"

rules = [
  {
    api_groups = [""]
    resources  = ["pods"]
    verbs      = ["get"]
  },
  {
    api_groups = ["apps"]
    resources  = ["deployments"]
    verbs      = ["get"]
  }
]