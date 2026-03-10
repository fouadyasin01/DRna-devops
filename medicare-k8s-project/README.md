# Medicare Platform -- Kubernetes Microservices Architecture

## Overview

This project demonstrates a **cloud‑native microservices platform
deployed on Kubernetes** using production‑oriented DevOps practices.

The system simulates a healthcare platform composed of multiple services
and a **replicated MySQL database architecture** designed for
scalability, reliability, and secure service communication.

The project demonstrates real Kubernetes platform concepts including:

-   Microservices deployments
-   Stateful workloads
-   MySQL replication
-   Horizontal Pod Autoscaling
-   Network Policies (Zero‑Trust networking)
-   Gateway API ingress
-   Load testing and autoscaling validation
-   Container image vulnerability scanning with Trivy

------------------------------------------------------------------------

# Architecture

![Architecture Diagram](docs/architecture.jpeg)

### Architecture Layers

The platform is composed of four logical layers:

1.  **Ingress Layer**
2.  **Application Layer**
3.  **Database Routing Layer**
4.  **Database Tier (StatefulSet)**


------------------------------------------------------------------------

# Ingress Layer

External traffic enters the cluster using **Gateway API powered by NGINX
Gateway Fabric**.

Client traffic flow:

    Client → Gateway → Kubernetes Services

This provides:

-   Layer 7 routing
-   modern Kubernetes ingress architecture
-   flexible traffic management

------------------------------------------------------------------------

# Application Layer

The platform contains two microservices.

## portal-service

Responsible for **patient record management**.

Endpoints:

    GET /patients
    POST /patients

The deployment includes:

- Kubernetes Deployment
- Horizontal Pod Autoscaler (HPA)

------------------------------------------------------------------------

## messaging-service

Responsible for **managing patient messaging conversations**.

Endpoints:

    GET /messages
    POST /messages

The deployment includes:

-   Kubernetes Deployment
-   Horizontal Pod Autoscaler (HPA)

------------------------------------------------------------------------

# Database Routing Strategy

Two Kubernetes services separate **read and write database traffic**.

    mysql-read
    mysql-write

This improves scalability while preserving consistency where required.

------------------------------------------------------------------------

## Patient Service Database Routing

### GET /patients → mysql-read

Read requests are routed through:

    portal-service → mysql-read → MySQL replicas

The `mysql-read` service distributes requests across **all database
pods** in the StatefulSet.

Benefits:

-   distributes read load
-   protects the primary database
-   enables horizontal scaling for reads

------------------------------------------------------------------------

### POST /patients → mysql-write

Write requests go through:

    portal-service → mysql-write → MySQL primary

This ensures:

-   correct replication
-   consistent writes
-   reliable data propagation to replicas

------------------------------------------------------------------------

## Messaging Service Database Routing

Both messaging operations use the **primary database**:

    messaging-service → mysql-write → MySQL primary

Endpoints:

- `GET /messages/<conversation_id>`
- `POST /messages`

Both operations route to:

    mysql-write

### Reason

Messaging workloads require **strong consistency**.

Replication lag could cause:

- missing messages
- inconsistent chat history
- out-of-order message retrieval

Therefore all reads and writes go to the **primary database (`mysql-write`)**.

### Validation

The following test demonstrates that both read and write operations are handled by the **primary database**.

A message is inserted using `POST /messages`, and a subsequent `GET /messages/<conversation_id>` confirms that the new message is stored and retrieved from the **primary database pod (`mysql-0`)**.

![Messaging service database routing](docs/screens/messaging-primary-routing.jpeg)

------------------------------------------------------------------------

# Database Tier (StatefulSet)

The database layer uses a **MySQL StatefulSet**.

Example topology:

    mysql-0  → Primary
    mysql-1  → Replica
    mysql-2  → Replica
    mysql-3  → Replica

Replication propagates writes from the **primary** to all **replicas**.


------------------------------------------------------------------------

# Network Security

The platform implements **zero-trust networking** using Kubernetes **NetworkPolicies**.

A **default-deny policy** blocks all ingress and egress traffic within the `medicare` namespace.  
Only explicitly authorized communication paths are permitted, enforcing a **least-privilege network model**.

## Allowed Communication

| Source | Destination | Purpose |
|------|------|------|
| Gateway | medicare-portal | External HTTP traffic |
| Gateway | messaging-service | External HTTP traffic |
| medicare-portal | MySQL | Application access to the database tier |
| messaging-service | MySQL | Application access to the database tier |
| MySQL pods | MySQL pods | Replication traffic |
| Application pods | Kubernetes DNS | Service discovery |

Application pods (`medicare-portal`, `messaging-service`) are allowed to **egress to the database tier and DNS**, while MySQL pods accept traffic only from authorized application services and other MySQL replicas to support replication.

------------------------------------------------------------------------

# Database Replication and Read Load Validation

This validation demonstrates that the MySQL database architecture in the Medicare platform supports:

- **Primary → replica replication**
- **Read/write traffic separation**
- **Horizontal scaling with Kubernetes StatefulSets**
- **Read load distribution across database pods**

---
## Step 1 — Initial Topology and Scaling

The database initially runs with **two pods**:

```
mysql-0 (primary)
mysql-1 (replica)
```

A read test against `/patients` confirms that requests are routed through the **`mysql-read` service** and distributed across both database pods.

The StatefulSet is then scaled:

```bash
kubectl -n medicare scale statefulset mysql --replicas=4
```

Resulting topology:

```
mysql-0
mysql-1
mysql-2
mysql-3
```

![Initial topology and scaling](docs/screens/db-validation-step1.jpeg)

---

## Step 2 — Read Distribution After Scaling

The read test is executed again.

Responses are now served by:

```
mysql-0
mysql-1
mysql-2
mysql-3
```

All pods return **identical records**, confirming:

- replication consistency
- load distribution across replicas

![Read distribution across MySQL pods](docs/screens/db-validation-step2.jpeg)

---

## Step 3 — Insert Record Through API

A new patient record is created using the application API.

```bash
curl -s -X POST http://www.medicare.local.com/patients   -H "Content-Type: application/json"   -d '{
    "first_name": "Fouad",
    "last_name": "Yasin",
    "date_of_birth": "1990-01-01",
    "mrn": "MRN-9999",
    "status": "active"
  }' | jq
```

The API response confirms that writes are routed through **`mysql-write`** and handled by the **primary database (`mysql-0`)**.

![Insert record through API](docs/screens/db-validation-step3.jpeg)

---

## Step 4 — Replication Verification

After inserting the record, the read test is executed again.

The newly inserted patient **Fouad Yasin** appears in responses from:

```
mysql-0
mysql-1
mysql-2
mysql-3
```

Each pod now returns the same dataset including:

```
MRN-001234 | John Doe
MRN-001238 | Michael Brown
MRN-9999   | Fouad Yasin
```

This confirms that replication propagated the update across all replicas.

![Replication verification](docs/screens/db-validation-step4.jpeg)

## Result

This validation confirms that the platform successfully implements:

- **MySQL primary/replica replication**
- **Kubernetes StatefulSet scaling**
- **Service-based read/write separation**
- **Read load balancing across database pods**
- **Reliable replication of newly inserted records**


## Future Extension: Analytics Database

Because StatefulSet pods have **stable DNS identities**, Kubernetes
allows targeting specific pods using:

    statefulset.kubernetes.io/pod-name

This enables creation of dedicated services for specific replicas.

Example:

    mysql-analytics → mysql-3

An analytics service could use this replica:

    analytics-service → mysql-analytics

This allows heavy workloads such as:

-   illness trend analysis
-   patient record insights
-   reporting systems

to run **without impacting the production primary database**.



------------------------------------------------------------------------

# Horizontal Pod Autoscaling

Both application services support automatic scaling using **Kubernetes
HPA**.

Example configuration:

``` yaml
minReplicas: 1
maxReplicas: 6
averageUtilization: 70
```

------------------------------------------------------------------------
# Load Testing Demonstration

To validate **Horizontal Pod Autoscaling (HPA)** behavior, sustained load was generated against the application API.

## Load Generation

A rapid request loop was used to continuously send requests to the patient API endpoint:

```bash
while sleep 0.05; do
  curl -s http://www.medicare.local.com/patients
done
```

This loop generates frequent requests to the `GET /patients` endpoint exposed through the Gateway, increasing CPU utilization in the `medicare-portal` pods.

## Observed Behavior

During the load test, the **Horizontal Pod Autoscaler** monitored CPU metrics and dynamically adjusted the number of replicas.

Observed scaling pattern:

```
medicare-portal
1 → 2 → 3 replicas
```

Once the load stopped, Kubernetes automatically scaled the deployment back down:

```
3 → 2 → 1 replicas
```
## Result

The load test confirms that:

- Kubernetes **HPA reacts automatically to CPU pressure**
- The `medicare-portal` deployment **scales out under load**
- Pods are **created and removed dynamically based on demand**
- The system **returns to a minimal footprint when traffic stops**

![HPA scaling behavior](docs/screens/hpa-scaling.jpeg)

------------------------------------------------------------------------

# Container Image Security (Trivy)

Container images were scanned using **Trivy** to detect and remediate vulnerabilities in both application services.

Initial scans identified **HIGH severity vulnerabilities** originating from the base image and outdated dependencies.
The images were hardened by upgrading vulnerable packages and rebuilding the containers using a **minimal Alpine-based image**.

---

## medicare-portal Image Scan

| Stage | Critical | High |
|------|------|------|
| Before Hardening | 0 | 8 |
| After Hardening | 0 | 0 |

Full scan reports:

```
security/portal-trivy-before.txt
security/portal-trivy-after.txt
```

---

## messaging-service Image Scan

| Stage | Critical | High |
|------|------|------|
| Before Hardening | 0 | 8 |
| After Hardening | 0 | 0 |

Full scan reports:

```
security/messaging-trivy-before.txt
security/messaging-trivy-after.txt
```

Both container images were rebuilt and validated to ensure no remaining **HIGH or CRITICAL vulnerabilities** were present.



------------------------------------------------------------------------

# Repository Structure

```
medicare-k8s-project
│
├── .env.example
├── compose.yaml
├── README.md
│
├── init-db
│   └── MySQL initialization script
│
├── k8s
│   ├── db.yaml
│   ├── configmaps.yaml
│   ├── gateway.yaml
│   ├── medicare-portal.yaml
│   ├── messaging-service.yaml
│   ├── hpa-portal.yaml
│   ├── hpa-messaging.yaml
│   │
│   └── netpol
│       ├── netpol-default-deny.yaml
│       ├── netpol-allow-dns-egress.yaml
│       ├── netpol-gateway-to-portal.yaml
│       ├── netpol-gateway-to-messaging.yaml
│       ├── netpol-app-egress-mysql.yaml
│       ├── netpol-portal-to-mysql.yaml
│       ├── netpol-messaging-to-mysql.yaml
│       └── netpol-mysql-replication.yaml
│
├── medicare-portal
│   ├── Dockerfile
│   ├── .dockerignore
│   ├── app.py
│   └── requirements.txt
│
├── messaging-service
│   ├── Dockerfile
│   ├── .dockerignore
│   ├── app.py
│   └── requirements.txt
│
├── security
│   ├── portal-trivy-before.txt
│   ├── portal-trivy-after.txt
│   ├── messaging-trivy-before.txt
│   └── messaging-trivy-after.txt
│
└── docs
    ├── architecture.jpeg
    └── screens
```

------------------------------------------------------------------------

