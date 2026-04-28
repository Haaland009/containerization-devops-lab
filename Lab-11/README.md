# Lab 11 — Orchestration using Docker Compose & Docker Swarm

## Student Information
| Field        | Details                         |
|--------------|---------------------------------|
| Name         | Lekhit Mehta                    |
| SAP ID       | 500120371                       |
| Batch        | B-3                             |
| Program      | B.Tech CSE (CCVT) — 3rd Year   |
| Subject      | Containerization and DevOps Lab |

## Objective

To understand container orchestration by extending Docker Compose to Docker Swarm, deploying a stack, scaling services, and observing self-healing (automatic container recovery) using a WordPress and MySQL setup.

## Theory / Concepts Covered

**Docker Swarm** is Docker's built-in orchestration tool that turns Docker hosts into a cluster. It enables service scaling, load balancing, and self-healing without additional tools.

**Key Concepts:** Manager Node, Worker Node, Stack, Service, Self-Healing, Desired State Reconciliation.

## Tools & Technologies Used

- Docker Engine (Swarm mode)
- Docker Compose
- WordPress, MySQL

## Files in this Lab

| File/Folder    | Description                                                  |
|----------------|--------------------------------------------------------------|
| README.md      | This experiment documentation                                |
| screenshots/   | Output screenshots from Swarm operations                     |

## Experiment Steps

### Task 1: Initialize Docker Swarm

```bash
docker swarm init
docker node ls
```

### Task 2: Deploy as a Stack

Using the `docker-compose.yml` from Lab 06 (WordPress + MySQL):

```bash
docker stack deploy -c docker-compose.yml wpstack
```

### Task 3: Verify the Deployment

```bash
docker service ls
docker service ps wpstack_wordpress
docker ps
```

<img width="1243" height="120" alt="Service List" src="https://github.com/user-attachments/assets/190defea-75f7-4ae0-85eb-8d4bf78796ff" />

### Task 4: Access WordPress

Open browser: `http://localhost:8081`

### Task 5: Scale the Application

```bash
docker service scale wpstack_wordpress=3
```

<img width="1097" height="146" alt="Scale WordPress" src="https://github.com/user-attachments/assets/76a62cde-39b7-484e-bc64-761a2280e48a" />

Verify:
```bash
docker service ls
docker service ps wpstack_wordpress
docker ps | grep wordpress
```

Swarm automatically balances traffic among all 3 containers on port 8081.

### Task 6: Test Self-Healing

```bash
# Find a WordPress container ID
docker ps | grep wordpress

# Kill it to simulate a crash
docker kill <container-id>

# Watch Swarm recreate it automatically
docker service ps wpstack_wordpress
docker ps | grep wordpress
```

<img width="1232" height="156" alt="Self-Healing" src="https://github.com/user-attachments/assets/a1e5ffe4-5b64-4d43-a455-64256da2fc40" />

The killed container is shut down and a new one is automatically created to maintain 3 replicas.

### Task 7: Cleanup

```bash
docker stack rm wpstack
docker swarm leave --force
```

## Expected Output / Results

- Swarm initialized with current machine as manager
- WordPress + MySQL deployed via `docker stack deploy`
- WordPress accessible at `http://localhost:8081`
- Scaled from 1 to 3 replicas with automatic load balancing
- Self-healing: killed container automatically replaced

## Key Learnings / Observations

- Docker Swarm reuses `docker-compose.yml`, making the transition seamless
- Scaling is a single command with automatic load balancing
- Self-healing ensures high availability by maintaining desired replica count
- Swarm mode is built into Docker — no additional installation needed
- For complex orchestration, Kubernetes is the industry standard

## References

- [Docker Swarm Documentation](https://docs.docker.com/engine/swarm/)
- [Docker Stack Deploy](https://docs.docker.com/reference/cli/docker/stack/deploy/)
- [Docker Service Scale](https://docs.docker.com/reference/cli/docker/service/scale/)
