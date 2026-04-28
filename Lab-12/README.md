# Lab 12 — Container Orchestration using Kubernetes

## Student Information
| Field        | Details                         |
|--------------|---------------------------------|
| Name         | Lekhit Mehta                    |
| SAP ID       | 500120371                       |
| Batch        | B-3                             |
| Program      | B.Tech CSE (CCVT) — 3rd Year   |
| Subject      | Containerization and DevOps Lab |

## Objective

To learn Kubernetes concepts (Pods, Deployments, Services, ReplicaSets), deploy and scale a WordPress application, demonstrate self-healing, and compare Kubernetes with Docker Swarm.

## Theory / Concepts Covered

**Kubernetes (K8s)** is the industry-standard container orchestration platform for automating deployment, scaling, and management of containerized applications.

**Why Kubernetes over Docker Swarm:**

<img width="646" height="225" alt="K8s vs Swarm" src="https://github.com/user-attachments/assets/e37cbf91-7152-458d-9a07-81bde0e80d04" />

**Core Concepts:**

<img width="1075" height="227" alt="Core Concepts" src="https://github.com/user-attachments/assets/58a05eaa-e2e1-4a69-9851-78badad1ab47" />

## Tools & Technologies Used

- Kubernetes (k3d or Minikube)
- kubectl CLI
- WordPress (Docker image)
- kubeadm, Calico (network plugin)

## Files in this Lab

| File/Folder    | Description                                                  |
|----------------|--------------------------------------------------------------|
| README.md      | This experiment documentation                                |
| screenshots/   | Output screenshots from Kubernetes operations                |

## Experiment Steps

### Part A — Core Tasks

#### Task 1: Create a Deployment

Create `wordpress-deployment.yaml`:
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: wordpress
spec:
  replicas: 2
  selector:
    matchLabels:
      app: wordpress
  template:
    metadata:
      labels:
        app: wordpress
    spec:
      containers:
      - name: wordpress
        image: wordpress:latest
        ports:
        - containerPort: 80
```

```bash
kubectl apply -f wordpress-deployment.yaml
```

<img width="1272" height="695" alt="Deployment Created" src="https://github.com/user-attachments/assets/4faa2d90-c775-4168-ab64-e9f5faf21af5" />

#### Task 2: Expose as a Service

Create `wordpress-service.yaml`:
```yaml
apiVersion: v1
kind: Service
metadata:
  name: wordpress-service
spec:
  type: NodePort
  selector:
    app: wordpress
  ports:
    - port: 80
      targetPort: 80
      nodePort: 30007
```

```bash
kubectl apply -f wordpress-service.yaml
```

#### Task 3: Verify

```bash
kubectl get pods
kubectl get svc
```

<img width="1177" height="145" alt="Get Pods and Services" src="https://github.com/user-attachments/assets/4cc9f6ea-5ea4-42b8-ae6d-80d037e9ceb6" />

Access: `http://localhost:30007`

<img width="1157" height="262" alt="WordPress Running" src="https://github.com/user-attachments/assets/1fc4df71-a668-4228-8d2e-cbf55d4b1eaf" />

#### Task 4: Scale the Deployment

```bash
kubectl scale deployment wordpress --replicas=4
kubectl get pods
```

<img width="1227" height="146" alt="Scaled to 4" src="https://github.com/user-attachments/assets/9a6c43f0-1716-4c32-8bea-9e253ef89bff" />

#### Task 5: Self-Healing Demonstration

```bash
kubectl get pods
kubectl delete pod <pod-name>
kubectl get pods
# Still 4 pods — deleted pod is automatically recreated
```

### Part B — Cluster Information

```bash
kubectl get nodes
kubectl cluster-info
```

<img width="1265" height="121" alt="Cluster Info" src="https://github.com/user-attachments/assets/8f8825a9-e0bf-42b9-a02a-e5bf08b66425" />

### Part C — Swarm vs Kubernetes Comparison

<img width="582" height="227" alt="Swarm vs K8s" src="https://github.com/user-attachments/assets/9de2df15-f6f2-43c9-bee9-119713bfda3a" />

### Part D — Advanced: Real Cluster with kubeadm

```bash
# Install kubeadm, kubelet, kubectl
sudo apt install -y kubeadm kubelet kubectl

# Initialize control plane (master only)
sudo kubeadm init

# Set up kubeconfig
mkdir -p $HOME/.kube
sudo cp /etc/kubernetes/admin.conf $HOME/.kube/config

# Install Calico network plugin
kubectl apply -f https://docs.projectcalico.org/manifests/calico.yaml
```

<img width="1240" height="497" alt="Calico Install" src="https://github.com/user-attachments/assets/b4414efc-0b88-48f0-84d7-71f426bd0b66" />

```bash
# Join worker nodes
kubeadm join <master-ip>:6443 --token <token> --discovery-token-ca-cert-hash sha256:<hash>

# Verify
kubectl get nodes
```

### Command Cheat Sheet

<img width="657" height="365" alt="Command Cheat Sheet" src="https://github.com/user-attachments/assets/1a328d12-6829-40e0-a79d-73d9cef23e14" />

## Expected Output / Results

- WordPress deployed with 2 replicas, accessible at `http://localhost:30007`
- Scaled from 2 to 4 replicas successfully
- Self-healing: deleted pod automatically recreated
- Cluster info shows nodes and control plane status

## Key Learnings / Observations

- Kubernetes provides declarative infrastructure management via YAML manifests
- Deployments ensure desired state is maintained automatically (self-healing)
- Services abstract pod networking and provide stable endpoints
- Scaling is a single command with zero-downtime capabilities
- Kubernetes is the industry standard for production orchestration
- kubeadm enables production-grade multi-node cluster setup

## References

- [Kubernetes Official Documentation](https://kubernetes.io/docs/)
- [kubectl Cheat Sheet](https://kubernetes.io/docs/reference/kubectl/cheatsheet/)
- [Kubernetes Deployments](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/)
- [kubeadm Documentation](https://kubernetes.io/docs/setup/production-environment/tools/kubeadm/)
