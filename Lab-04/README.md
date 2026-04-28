# Lab 04 — Docker Essentials: Dockerfile, Multi-stage Builds, and Docker Hub

## Student Information
| Field        | Details                         |
|--------------|---------------------------------|
| Name         | Lekhit Mehta                    |
| SAP ID       | 500120371                       |
| Batch        | B-3                             |
| Program      | B.Tech CSE (CCVT) — 3rd Year   |
| Subject      | Containerization and DevOps Lab |

## Objective

To learn Docker essentials including containerizing applications using Dockerfile, using `.dockerignore`, image tagging, multi-stage builds, publishing to Docker Hub, and building both Python Flask and Node.js applications.

## Theory / Concepts Covered

**Dockerfile** defines instructions to build a Docker image (`FROM`, `WORKDIR`, `COPY`, `RUN`, `EXPOSE`, `CMD`). **`.dockerignore`** excludes unnecessary files from the build context. **Multi-stage Builds** separate build and runtime for smaller production images. **Docker Hub** is a cloud registry for distributing images.

## Tools & Technologies Used

- Docker Engine (Docker CLI)
- Python 3.9 (Flask), Node.js 18 (Express)
- Docker Hub (container registry)

## Files in this Lab

| File/Folder          | Description                                              |
|----------------------|----------------------------------------------------------|
| README.md            | This experiment documentation                            |
| Dockerfile.flask     | Dockerfile for the Python Flask application              |
| Dockerfile.node      | Dockerfile for the Node.js Express application           |
| Dockerfile.multistage| Multi-stage Dockerfile for optimized Flask builds        |
| main.py              | Python Flask application source code                     |
| app.js               | Node.js Express application source code                  |
| package.json         | Node.js dependencies manifest                            |
| requirements.txt     | Python dependencies (Flask)                              |
| screenshots/         | Output screenshots from building and running containers  |

## Experiment Steps

### Part 1: Containerizing a Python Flask Application

Create the Flask application (`main.py`):

![main.py](screenshots/main.py.png)

Create the Dockerfile:

![Dockerfile](screenshots/Dockerfile.png)

### Part 2: Building Docker Images

```bash
docker build -t my-flask-app .
docker images
```

![Docker Build](screenshots/Dockerbuild.png)

### Part 3: Running Containers

```bash
docker run -d -p 5000:5000 --name flask-container my-flask-app
curl http://localhost:5000
docker ps
```

![Docker Run](screenshots/Dockerrun.png)

![Running Container](screenshots/image-2.png)

### Part 4: Multi-stage Builds

Build and compare sizes:

```bash
docker build -t flask-regular .
docker build -f Dockerfile.multistage -t flask-multistage .
docker images | grep flask-
```

![Multi-stage Dockerfile](screenshots/Dockermultistage.png)

![Docker Build Multi-stage](screenshots/dockerbuild2.png)

![Image Size Comparison](screenshots/dockerimges2.png)

### Part 5: Publishing to Docker Hub

```bash
docker login
docker tag my-flask-app:latest username/my-flask-app:1.0
docker push username/my-flask-app:1.0
```

![Docker Pull](screenshots/Dockerpull.png)

![Run from Hub](screenshots/run5000.png)

### Part 6: Node.js Application

Create Node.js app:

![Node App Directory](screenshots/nodeapp.png)

![app.js](screenshots/app.js.png)

![package.json](screenshots/package.png)

Build and run:
```bash
docker build -t my-node-app .
docker run -d -p 3000:3000 --name node-container my-node-app
curl http://localhost:3000
```

![Node Dockerfile](screenshots/image-4.png)

![Build Node App](screenshots/image-5.png)

![Run Node App](screenshots/image-6.png)

![Test Node App](screenshots/testnodeapp.png)

## Expected Output / Results

- Flask app responds with "Hello from Docker!" at `http://localhost:5000`
- Node.js app responds with "Hello from Node.js Docker!" at `http://localhost:3000`
- Multi-stage build produces an image ~40% smaller than the regular build
- Images successfully pushed to Docker Hub

## Key Learnings / Observations

- Dockerfiles provide a reproducible, version-controlled way to build container images.
- `.dockerignore` reduces build context size and improves security.
- Multi-stage builds are essential for production — they dramatically reduce image size.
- Running containers as non-root users (via `USER`) is a security best practice.
- Docker Hub enables easy sharing and distribution of container images.
- Image tagging with semantic versioning helps manage deployments and rollbacks.

## References

- [Dockerfile Reference](https://docs.docker.com/reference/dockerfile/)
- [Multi-stage Builds](https://docs.docker.com/build/building/multi-stage/)
- [Docker Hub](https://hub.docker.com/)
- [Flask Documentation](https://flask.palletsprojects.com/)
- [Express.js Documentation](https://expressjs.com/)
