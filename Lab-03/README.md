# Lab 03 — Deploying NGINX Using Different Base Images and Comparing Docker Image Layers

## Student Information
| Field        | Details                         |
|--------------|---------------------------------|
| Name         | Lekhit Mehta                    |
| SAP ID       | 500120371                       |
| Batch        | B-3                             |
| Program      | B.Tech CSE (CCVT) — 3rd Year   |
| Subject      | Containerization and DevOps Lab |

## Objective

To deploy the NGINX web server using three different Docker base images — Official, Ubuntu, and Alpine — and compare their image size, layer count, startup performance, and security characteristics.

## Theory / Concepts Covered

**NGINX** is a high-performance web server, reverse proxy, load balancer, and API gateway with an event-driven asynchronous architecture.

**Docker Image Layers:** Each Dockerfile instruction creates a new layer. More layers = bigger image, slower pull, larger attack surface. Optimizing layers is crucial for production.

| Base Image       | Description                              |
|------------------|------------------------------------------|
| Official `nginx` | Pre-built, optimized production image    |
| `ubuntu:22.04`   | Full Linux OS with many tools included   |
| `alpine:latest`  | Lightweight minimal Linux (~5 MB base)   |

## Tools & Technologies Used

- Docker Engine (Docker CLI)
- Nginx, Ubuntu 22.04, Alpine Linux base images

## Files in this Lab

| File/Folder    | Description                                                          |
|----------------|----------------------------------------------------------------------|
| README.md      | This experiment documentation                                        |
| screenshots/   | Output screenshots from building and running containers              |

## Experiment Steps

### Part 1 — Deploy NGINX Using Official Image

```bash
docker pull nginx:latest
```

![Docker Pull](screenshots/Dockerpull.png)

```bash
docker run -d --name nginx-official -p 8080:80 nginx
```

![Docker Run](screenshots/Dockerrun.png)

```bash
curl http://localhost:8080
```

![Verify](screenshots/Verify.png)

### Part 2 — Custom NGINX Using Ubuntu Base Image

Create a Dockerfile:
```dockerfile
FROM ubuntu:22.04
RUN apt-get update && \
    apt-get install -y nginx && \
    apt-get clean && \
    rm -rf /var/lib/apt/lists/*
EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]
```

Build the image:
```bash
docker build -t nginx-ubuntu .
```

![Build Image](screenshots/Buildimage.png)

Run the container:
```bash
docker run -d --name nginx-ubuntu -p 8081:80 nginx-ubuntu
```

![Docker Run Ubuntu](screenshots/Dockerun.png)

Check image size:
```bash
docker images nginx-ubuntu
```

![Docker Images](screenshots/Dockerimages.png)

### Part 3 — Custom NGINX Using Alpine Base Image

Create a Dockerfile:
```dockerfile
FROM alpine:latest
RUN apk add --no-cache nginx
EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]
```

Build:
```bash
docker build -t nginx-alpine .
```

![Docker Build Alpine](screenshots/Dockerbuild.png)

Run:
```bash
docker run -d --name nginx-alpine -p 8082:80 nginx-alpine
```

![Docker Run Alpine](screenshots/Dockeruncontainer.png)

### Part 4 — Compare Image Sizes

```bash
docker images | grep nginx
```

![Compare Images](screenshots/Compareimages.png)

| Image Type     | Approximate Size |
|----------------|------------------|
| `nginx:latest` | ~140 MB          |
| `nginx-ubuntu` | ~220 MB+         |
| `nginx-alpine` | ~25 MB           |

### Part 5 — Serve Custom HTML Page

```bash
mkdir html
echo "<h1>Hello from Docker NGINX</h1>" > html/index.html
docker run -d -p 8083:80 -v $(pwd)/html:/usr/share/nginx/html nginx
```

![Create HTML](screenshots/Createhtml.png)

![Run and Verify](screenshots/runandverify.png)

## Expected Output / Results

- All three Nginx containers serve web pages on different ports (8080, 8081, 8082)
- Alpine image is ~25 MB vs Ubuntu's ~220 MB
- Custom HTML served via volume mount at `http://localhost:8083`

## Key Learnings / Observations

- Alpine images are dramatically smaller and faster to pull, ideal for CI/CD and cloud environments.
- Ubuntu images include unnecessary packages, increasing attack surface and image size.
- Official Nginx images are pre-optimized for production with a good balance of size and functionality.
- Fewer image layers result in faster builds, smaller images, and better security.
- Volume mounts allow serving custom content without rebuilding the image.
- Understanding layer structure is crucial for writing efficient Dockerfiles.

## References

- [Docker Official Documentation](https://docs.docker.com/)
- [Nginx Official Documentation](https://nginx.org/en/docs/)
- [Alpine Linux](https://alpinelinux.org/)
- [Best Practices for Writing Dockerfiles](https://docs.docker.com/develop/develop-images/dockerfile_best-practices/)
