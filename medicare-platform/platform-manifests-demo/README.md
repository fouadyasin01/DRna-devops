## Purpose

This directory contains Kubernetes manifests applied using kubectl.

These manifests replicate the same platform resources defined in Terraform, including:
- Namespace
- ResourceQuota
- LimitRange
- NetworkPolicy
- RBAC

They are provided for comparison purposes to illustrate how the same infrastructure can be managed using native Kubernetes manifests.

While this approach can be slower and more error-prone due to the lack of state management and planning, it helps highlight the benefits of Infrastructure as Code.

Terraform remains the primary method for managing infrastructure, as it provides consistency, versioning, and better control over changes, which is especially important for enforcing security and compliance requirements such as HIPAA.