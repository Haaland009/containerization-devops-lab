# Containerization and DevOps Lab — Lab File

## Student Information
| Field         | Details                         |
|---------------|---------------------------------|
| Name          | Lekhit Mehta                    |
| SAP ID        | 500120371                       |
| Batch         | B-3                             |
| Program       | B.Tech CSE (CCVT) — 3rd Year   |
| Subject       | Containerization and DevOps Lab |
| Academic Year | 2024–25                         |

## About This Repository

This repository contains a comprehensive collection of lab experiments for the **Containerization and DevOps** subject. The experiments cover the full spectrum of modern DevOps practices — from virtual machine and container fundamentals through Docker image optimization, multi-container orchestration with Docker Compose and Swarm, CI/CD pipeline automation with Jenkins, configuration management with Ansible, static code analysis with SonarQube, and production-grade container orchestration with Kubernetes.

## Lab Index

| Lab No. | Experiment Title                                                              | Key Topics                                      | Folder    |
|---------|-------------------------------------------------------------------------------|--------------------------------------------------|-----------|
| Lab 01  | Comparison of Virtual Machines (VMs) and Containers using Ubuntu and Nginx    | VMs, Containers, VirtualBox, Vagrant, Docker     | [Lab-01](Lab-01/) |
| Lab 02  | Docker Installation, Configuration, and Running Images                        | Docker CLI, Images, Containers, Port Mapping     | [Lab-02](Lab-02/) |
| Lab 03  | Deploying NGINX Using Different Base Images and Comparing Docker Image Layers | Nginx, Alpine, Ubuntu, Image Layers, Optimization| [Lab-03](Lab-03/) |
| Lab 04  | Docker Essentials: Dockerfile, Multi-stage Builds, and Docker Hub             | Dockerfile, Multi-stage, Tagging, Docker Hub     | [Lab-04](Lab-04/) |
| Lab 05  | Docker Volumes, Environment Variables, Monitoring & Networks                  | Volumes, Env Vars, Stats, Bridge/Host Networks   | [Lab-05](Lab-05/) |
| Lab 06  | Comparison of Docker Run and Docker Compose                                   | docker run vs Compose, WordPress + MySQL         | [Lab-06](Lab-06/) |
| Lab 07  | CI/CD Pipeline using Jenkins, GitHub and Docker Hub                           | Jenkins, Webhooks, Jenkinsfile, CI/CD            | [Lab-07](Lab-07/) |
| Lab 09  | Ansible: Configuration Management and Automation                              | Ansible, Playbooks, Inventory, SSH, Idempotency  | [Lab-09](Lab-09/) |
| Lab 10  | SonarQube — Static Code Analysis                                              | SonarQube, Code Smells, Bugs, Quality Gates      | [Lab-10](Lab-10/) |
| Lab 11  | Orchestration using Docker Compose & Docker Swarm                             | Docker Swarm, Stacks, Scaling, Self-Healing      | [Lab-11](Lab-11/) |
| Lab 12  | Container Orchestration using Kubernetes                                      | Kubernetes, Pods, Deployments, Services, kubectl  | [Lab-12](Lab-12/) |

## Tools & Technologies

The following tools and technologies are used across the lab experiments:

- **Containerization:** Docker Engine, Docker CLI, Docker Desktop
- **Orchestration:** Docker Compose, Docker Swarm, Kubernetes (k3d/Minikube/kubeadm)
- **CI/CD:** Jenkins (LTS), GitHub Webhooks, Jenkinsfile
- **Configuration Management:** Ansible (Playbooks, Inventory, Modules)
- **Code Quality:** SonarQube, Sonar Scanner, Maven
- **Virtualization:** Oracle VirtualBox, Vagrant, WSL 2
- **Languages & Frameworks:** Python (Flask), Node.js (Express), Java
- **Networking:** Docker Networks (Bridge, Host, Overlay), Calico
- **Version Control:** Git, GitHub
- **Operating Systems:** Ubuntu 22.04, Alpine Linux, Windows (WSL)

## How to Use This Repository

```bash
# Clone the repository
git clone https://github.com/<your-username>/Containerization-and-devops-lab.git
cd Containerization-and-devops-lab

# Navigate to any lab
cd Lab-01

# Follow the README inside each lab folder for experiment steps
```

## Repository Structure

```
Containerization-and-devops-lab/
├── README.md
├── Lab-01/
│   ├── README.md
│   └── screenshots/
├── Lab-02/
│   ├── README.md
│   └── screenshots/
├── Lab-03/
│   ├── README.md
│   └── screenshots/
├── Lab-04/
│   ├── README.md
│   ├── Dockerfile.flask
│   ├── Dockerfile.node
│   ├── Dockerfile.multistage
│   ├── main.py
│   ├── app.js
│   ├── package.json
│   ├── requirements.txt
│   └── screenshots/
├── Lab-05/
│   ├── README.md
│   └── screenshots/
├── Lab-06/
│   ├── README.md
│   └── screenshots/
├── Lab-07/
│   ├── README.md
│   └── screenshots/
├── Lab-09/
│   ├── README.md
│   └── screenshots/
├── Lab-10/
│   ├── README.md
│   └── screenshots/
├── Lab-11/
│   ├── README.md
│   └── screenshots/
└── Lab-12/
    ├── README.md
    └── screenshots/
```
