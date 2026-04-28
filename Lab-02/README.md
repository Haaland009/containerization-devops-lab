# Lab 02 — Docker Installation, Configuration, and Running Images

## Student Information
| Field        | Details                         |
|--------------|---------------------------------|
| Name         | Lekhit Mehta                    |
| SAP ID       | 500120371                       |
| Batch        | B-3                             |
| Program      | B.Tech CSE (CCVT) — 3rd Year   |
| Subject      | Containerization and DevOps Lab |

## Objective

To install and configure Docker, pull Docker images from Docker Hub, run containers with port mapping, verify running containers, and manage the complete container lifecycle using Docker commands.

## Theory / Concepts Covered

**Docker** is an open-source containerization platform that allows applications to be packaged along with their dependencies into lightweight, portable containers. Containers run on a shared operating system kernel, making them faster and more resource-efficient than traditional virtual machines.

- **Docker Image:** A read-only template used to create containers.
- **Docker Container:** A running instance of a Docker image.
- **Docker Architecture:** Client–server model where the Docker client communicates with the Docker daemon.
- **Port Mapping:** The `-p` flag maps a host port to a container port for external access.

## Tools & Technologies Used

- Docker Desktop with WSL integration
- Docker CLI
- Nginx (official Docker image)
- Ubuntu (WSL distribution)

## Files in this Lab

| File/Folder    | Description                                                  |
|----------------|--------------------------------------------------------------|
| README.md      | This experiment documentation                                |
| screenshots/   | Output screenshots from Docker container lifecycle operations|

## Experiment Steps

### Step 1: Pull Docker Image from Docker Hub

```bash
docker pull nginx
```

This downloads the latest official Nginx image to the local system.

![Docker Pull](screenshots/image.png)

### Step 2: Run Container with Port Mapping

```bash
docker run -d -p 8080:80 nginx
```

- `-d` → Runs container in background (detached mode)
- `-p 8080:80` → Maps host port 8080 to container port 80
- `nginx` → Docker image name

![Docker Run](screenshots/Dockerrun.png)

### Step 3: Verify Running Containers

```bash
docker ps
```

This displays the container ID, image name, status, and port mapping.

### Step 4: Stop and Remove Container

```bash
docker stop <container_id>
docker rm <container_id>
```

![Container Removed](screenshots/Container_removed.png)

### Step 5: Remove Docker Image

```bash
docker rmi nginx
```

![Remove Image](screenshots/remove_image.png)

This frees disk space by deleting the unused image.

## Expected Output / Results

- Nginx image successfully pulled from Docker Hub
- Container running in detached mode with port 8080 mapped to container port 80
- `docker ps` shows the running container with status "Up"
- Nginx welcome page accessible at `http://localhost:8080`
- Container successfully stopped, removed, and image cleaned up

## Key Learnings / Observations

- Docker Hub serves as a central registry for pre-built container images, simplifying application deployment.
- Port mapping (`-p host:container`) is essential for accessing containerized services from the host machine.
- The container lifecycle follows a clear pattern: pull → run → stop → remove, making management predictable.
- Detached mode (`-d`) is critical for running services in the background without blocking the terminal.
- Removing unused images with `docker rmi` helps manage disk space effectively.

## References

- [Docker Official Documentation](https://docs.docker.com/)
- [Docker Hub — Nginx Image](https://hub.docker.com/_/nginx)
- [Docker CLI Reference](https://docs.docker.com/reference/cli/docker/)
- [Docker Get Started Guide](https://docs.docker.com/get-started/)
