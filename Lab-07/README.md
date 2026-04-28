# Lab 07 — CI/CD Pipeline using Jenkins, GitHub and Docker Hub

## Student Information
| Field        | Details                         |
|--------------|---------------------------------|
| Name         | Lekhit Mehta                    |
| SAP ID       | 500120371                       |
| Batch        | B-3                             |
| Program      | B.Tech CSE (CCVT) — 3rd Year   |
| Subject      | Containerization and DevOps Lab |

## Objective

To design and implement a complete CI/CD pipeline using Jenkins, integrating source code from GitHub, and automating the build and push of Docker images to Docker Hub via webhook triggers.

## Theory / Concepts Covered

**Jenkins** is a web-based GUI automation server for building, testing, and deploying software. It supports Pipeline as Code using a `Jenkinsfile` and has a rich plugin ecosystem.

**CI/CD:** Continuous Integration automatically builds and tests code after each commit. Continuous Deployment automatically delivers built artifacts (Docker images) to registries.

**Workflow:** `Developer → GitHub → Webhook → Jenkins → Build Docker Image → Push to Docker Hub`

## Tools & Technologies Used

- Jenkins (LTS Docker image)
- Docker & Docker Compose
- GitHub (source code + Jenkinsfile)
- Docker Hub (container registry)
- Python Flask, LocalTunnel

## Files in this Lab

| File/Folder    | Description                                           |
|----------------|-------------------------------------------------------|
| README.md      | This experiment documentation                         |
| screenshots/   | Output screenshots from Jenkins pipeline execution    |

## Experiment Steps

### Part A: GitHub Repository Setup

Project structure:
```
my-app/
├── app.py
├── requirements.txt
├── Dockerfile
└── Jenkinsfile
```

### Part B: Jenkins Setup using Docker

```yaml
version: '3.8'
services:
  jenkins:
    image: jenkins/jenkins:lts
    container_name: jenkins
    restart: always
    ports:
      - "8080:8080"
      - "50000:50000"
    volumes:
      - jenkins_home:/var/jenkins_home
      - /var/run/docker.sock:/var/run/docker.sock
    user: root
volumes:
  jenkins_home:
```

<img width="1202" height="598" alt="Jenkins Docker Compose" src="https://github.com/user-attachments/assets/c9d58226-56e8-4a4f-91b4-72e7f196940a" />

```bash
docker-compose up -d
# Access Jenkins at http://localhost:8080
docker exec -it jenkins cat /var/jenkins_home/secrets/initialAdminPassword
```

### Part C: Jenkins Configuration

Jenkins Plugin Installation:

<img width="1196" height="662" alt="Jenkins Plugin Setup" src="https://github.com/user-attachments/assets/3aa368dc-c540-49cc-9718-6263d3de2c75" />

### Part D: Pipeline Execution

Pipeline flow:

<img width="648" height="367" alt="Pipeline Flow" src="https://github.com/user-attachments/assets/605a76d3-3649-48df-a3f5-08b77b1b2e6e" />

### Part E: Jenkinsfile

```groovy
pipeline {
    agent any
    environment {
        IMAGE_NAME = "your-dockerhub-username/myapp"
    }
    stages {
        stage('Clone Source') {
            steps { git 'https://github.com/your-username/my-app.git' }
        }
        stage('Build Docker Image') {
            steps { sh 'docker build -t $IMAGE_NAME:latest .' }
        }
        stage('Login to Docker Hub') {
            steps {
                withCredentials([string(credentialsId: 'dockerhub-token', variable: 'DOCKER_TOKEN')]) {
                    sh 'echo $DOCKER_TOKEN | docker login -u your-dockerhub-username --password-stdin'
                }
            }
        }
        stage('Push to Docker Hub') {
            steps { sh 'docker push $IMAGE_NAME:latest' }
        }
    }
}
```

### Part F: GitHub Webhook + LocalTunnel

```bash
npx localtunnel --port 8080
```

## Expected Output / Results

- Jenkins automatically detects code changes via GitHub webhook
- Docker image is built and pushed to Docker Hub using stored credentials
- Full automated pipeline: push code → trigger build → push image

## Key Learnings / Observations

- Jenkins pipelines are code-driven via Jenkinsfile while providing a GUI dashboard
- Docker socket mounting allows Jenkins to control the host Docker engine directly
- Never hardcode secrets — always use Jenkins credential store
- Webhooks make CI/CD fully automatic and event-driven
- LocalTunnel exposes local Jenkins for webhook testing

## References

- [Jenkins Documentation](https://www.jenkins.io/doc/)
- [Jenkins Pipeline Syntax](https://www.jenkins.io/doc/book/pipeline/syntax/)
- [Docker Hub](https://hub.docker.com/)
- [GitHub Webhooks](https://docs.github.com/en/webhooks)
