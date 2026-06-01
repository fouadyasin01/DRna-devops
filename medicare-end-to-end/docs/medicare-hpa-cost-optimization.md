# Horizontal Pod Autoscaling and Cost Optimization

## Objective

Implement Horizontal Pod Autoscaling (HPA) for MediCare+ workloads, validate autoscaling behavior through load testing, and analyze cost optimization opportunities using Kubecost.

---

# HPA Configuration

The following Horizontal Pod Autoscalers were configured for workloads deployed using Argo Rollouts.

| Namespace | Workload | Metric | Target | Min Replicas | Max Replicas |
|------------|------------|------------|------------|------------|------------|
| medicare-prod | medicare-portal-prod | CPU | 60% | 2 | 4 |
| medicare-prod | medicare-messaging-prod | CPU | 60% | 3 | 10 |
| medicare-staging | medicare-portal-staging | CPU | 70% | 2 | 5 |
| medicare-staging | medicare-messaging-staging | CPU | 70% | 2 | 5 |

---

# Load Testing

A realistic traffic simulation was executed against the MediCare+ application endpoints across development, staging, and production environments.

The load test generated continuous requests against the Portal and Messaging services, simulating patient portal access and healthcare messaging traffic.

## Evidence

**Screenshot 1 – HPA Scaling Validation**

![HPA Scaling](images/task2-hpa-scaling.jpeg)

The production Portal workload exceeded the configured CPU threshold and triggered autoscaling.

Observed values:

```text
CPU Utilization: 8% → 152%
Configured Threshold: 60%
Replicas: 2 → 4
```

The HPA successfully scaled the workload from 2 replicas to 4 replicas during peak demand and later returned to the baseline replica count after traffic decreased.

---

# Autoscaling Results

## Scale-Up Validation

The production Portal service exceeded the configured CPU threshold multiple times during the test:

```text
149% / 60%
151% / 60%
152% / 60%
```

The HPA automatically increased the replica count from 2 to 4 replicas.

## Scale-Down Validation

After traffic returned to normal levels, CPU utilization dropped below the target threshold and the workload scaled back to the minimum configured replica count.

This validated both scale-up and scale-down behavior.

---

# Kubecost Cost Analysis

Kubecost was deployed to analyze workload resource consumption, efficiency, and cost allocation across the Kubernetes cluster.

## Cluster-Level Cost Analysis

**Screenshot 2 – Kubecost Cluster Allocation**

![Kubecost Cluster Allocation](images/task2-kubecost-cluster-1.jpeg)
![Kubecost Cluster Allocation](images/task2-kubecost-cluster-2.jpeg)

Cluster-wide analysis reported:

| Metric | Value |
|----------|----------|
| Total Cluster Cost | $3.16 |
| Idle Resource Cost | $2.28 |
| Cluster Efficiency | 55.2% |

### Key Finding

Idle resources represented the largest cost category in the cluster.

```text
Idle Cost: $2.28
Total Cost: $3.16
```

This indicates that a significant portion of infrastructure resources remained unused during normal operations.

---

## Workload-Level Cost Analysis

**Screenshot 3 – Kubecost Workload Allocation**

![Kubecost Workload Allocation](images/task2-kubecost-workloads.jpeg)

Analysis focused on the workloads managed by HPA:

- medicare-portal-prod
- medicare-messaging-prod
- medicare-portal-staging
- medicare-messaging-staging

Kubecost provided workload-level visibility into resource allocation and efficiency metrics for the services directly affected by autoscaling.

This ensured that optimization decisions were based on the workloads consuming resources rather than overall cluster averages.

---

# Cost Optimization Impact

Without autoscaling, the production Portal workload would require maintaining peak capacity continuously.

## Traditional Approach

```text
Portal Replicas = 4 (always running)
```

## HPA Approach

```text
Normal Traffic = 2 replicas
Peak Traffic = 4 replicas
```

### Estimated Savings

Baseline compute reduction:

```text
(4 - 2) / 4 × 100 = 50%
```

Estimated savings potential:

**50% reduction in baseline compute consumption**

This exceeds the required acceptance criterion of **30% savings potential**.

---

# Recommendations

1. Continue using HPA for production and staging workloads.
2. Monitor Kubecost metrics over a longer period to establish workload baselines.
3. Evaluate CPU and memory rightsizing opportunities identified by Kubecost.
4. Continue monitoring idle resource allocation and optimize unused capacity.
5. Consider integrating Cluster Autoscaler in future environments to optimize infrastructure-level scaling.

---

# Acceptance Criteria Validation

| Requirement | Status |
|------------|--------|
| HPA scales pods during peak hours | ✅ Completed |
| HPA scales down during low usage | ✅ Completed |
| Load tests prove autoscaling behavior | ✅ Completed |
| Cost optimization demonstrates at least 30% savings potential | ✅ Completed |

---

# Conclusion

Horizontal Pod Autoscaling was successfully implemented for the MediCare+ Portal and Messaging services in both staging and production environments. Load testing validated automatic scaling behavior, while Kubecost analysis provided visibility into workload consumption, cluster efficiency, and idle resource costs.

The solution achieved an estimated 50% reduction in baseline compute consumption while maintaining the ability to scale dynamically during periods of increased patient demand.