# Lab 05 — Docker Volumes, Environment Variables, Monitoring & Networks

## Student Information
| Field        | Details                         |
|--------------|---------------------------------|
| Name         | Lekhit Mehta                    |
| SAP ID       | 500120371                       |
| Batch        | B-3                             |
| Program      | B.Tech CSE (CCVT) — 3rd Year   |
| Subject      | Containerization and DevOps Lab |

## Objective

To understand and implement Docker volumes for persistent data storage, environment variables for application configuration, Docker monitoring commands for observability, and Docker networking for multi-container communication.

## Theory / Concepts Covered

**Docker Volumes:** Container data is ephemeral. Volumes provide persistent storage that survives container restarts and deletions. Types: anonymous, named, and bind mounts.

**Environment Variables:** Configure containerized apps at runtime via `-e` flag, `--env-file`, or Dockerfile `ENV`.

**Docker Monitoring:** Built-in with `docker stats`, `docker logs`, `docker top`, and `docker events`.

**Docker Networks:** Enable container-to-container communication. Types: bridge (default), host, none, overlay (Swarm).

## Tools & Technologies Used

- Docker Engine (Docker CLI)
- Nginx, MySQL 8.0, PostgreSQL 15, Redis 7
- Python Flask

## Files in this Lab

| File/Folder    | Description                                                           |
|----------------|-----------------------------------------------------------------------|
| README.md      | This experiment documentation                                         |
| screenshots/   | Output screenshots from volume, networking, and monitoring operations |

## Experiment Steps

### Part 1: Docker Volumes

#### Understanding Data Persistence

![Data Persistence Problem](screenshots/image1.png)

#### Volume Types — Named Volumes

```bash
docker volume create mydata
docker run -d -v mydata:/app/data --name web2 nginx
docker volume inspect mydata
```

![Named Volumes](screenshots/image-2.png)

#### Bind Mounts

```bash
mkdir ~/myapp-data
docker run -d -v ~/myapp-data:/app/data --name web3 nginx
```

#### Database with Persistent Storage

```bash
docker run -d --name mysql-db \
  -v mysql-data:/var/lib/mysql \
  -e MYSQL_ROOT_PASSWORD=${MYSQL_ROOT_PASSWORD} \
  mysql:8.0
```

#### Web App with Config Bind Mount

```bash
docker run -d --name nginx-custom -p 8080:80 \
  -v ~/nginx-config/nginx.conf:/etc/nginx/conf.d/default.conf nginx
```

![Volume Config](screenshots/image-11.png)

#### Volume Management

```bash
docker volume ls
docker volume create app-volume
docker volume inspect app-volume
docker volume prune
```

![Volume Management](screenshots/volumes.png)

![Volume Commands](screenshots/commands.png)

![Volume Commands 2](screenshots/commands2.png)

### Part 2: Environment Variables

#### Using `-e` flag and `--env-file`

```bash
docker run -d -e DATABASE_URL="postgres://user:pass@db:5432/mydb" -e DEBUG="true" -p 3000:3000 my-node-app
```

![Environment Variables](screenshots/image-12.png)

#### Environment Variables in Flask App

![Flask App with Env Vars](screenshots/image-13.png)

#### Dockerfile with ENV

![Dockerfile ENV](screenshots/image-14.png)

#### Test Environment Variables

```bash
docker exec flask-app env
docker exec flask-app printenv DATABASE_HOST
curl http://localhost:5000/config
```

![Test Env Vars](screenshots/image-15.png)

### Part 3: Docker Monitoring

#### docker stats — Real-time Metrics

```bash
docker stats
docker stats --no-stream
docker stats --format "table {{.Name}}\t{{.CPUPerc}}\t{{.MemUsage}}\t{{.NetIO}}"
```

![Docker Stats](screenshots/image-16.png)

#### docker logs — Application Logs

```bash
docker logs -f container-name
docker logs --tail 100 container-name
```

![Docker Logs](screenshots/image-17.png)

### Part 4: Docker Networks

#### Custom Bridge Network

```bash
docker network create my-network
docker run -d --name web1 --network my-network nginx
docker run -d --name web2 --network my-network nginx
docker exec web1 curl http://web2
```

![Bridge Network](screenshots/image-19.png)

#### Host Network

```bash
docker run -d --name host-app --network host nginx
```

![Host Network](screenshots/image-20.png)

#### None Network

```bash
docker run -d --name isolated-app --network none alpine sleep 3600
```

![None Network](screenshots/image-21.png)

### Part 5: Complete Real-World Example

```bash
docker network create myapp-network
docker run -d --name postgres --network myapp-network \
  -e POSTGRES_PASSWORD=${POSTGRES_PASSWORD} -v postgres-data:/var/lib/postgresql/data postgres:15
docker run -d --name redis --network myapp-network -v redis-data:/data redis:7-alpine
docker run -d --name flask-app --network myapp-network -p 5000:5000 flask-app:latest
```

![Final Setup](screenshots/last.png)

## Expected Output / Results

- Named volumes persist data across container restarts and removals
- Environment variables correctly configure application behavior at runtime
- `docker stats` shows real-time CPU, memory, and network usage
- Custom bridge networks enable container-to-container communication using service names

## Key Learnings / Observations

- Docker volumes are essential for any stateful application (databases, file uploads, logs).
- Named volumes are preferred over anonymous volumes for production use.
- Environment variables should be used for configuration — never hardcode secrets in Dockerfiles.
- Custom bridge networks provide DNS-based service discovery between containers.
- Docker monitoring commands provide comprehensive observability without third-party tools.
- The combination of volumes, env vars, and networks forms the foundation for multi-container architectures.

## References

- [Docker Volumes Documentation](https://docs.docker.com/storage/volumes/)
- [Docker Networking Documentation](https://docs.docker.com/network/)
- [Docker Environment Variables](https://docs.docker.com/compose/how-tos/environment-variables/)
- [Docker CLI — stats](https://docs.docker.com/reference/cli/docker/container/stats/)
