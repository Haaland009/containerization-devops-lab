# Lab 06 — Comparison of Docker Run and Docker Compose

## Student Information
| Field        | Details                         |
|--------------|---------------------------------|
| Name         | Lekhit Mehta                    |
| SAP ID       | 500120371                       |
| Batch        | B-3                             |
| Program      | B.Tech CSE (CCVT) — 3rd Year   |
| Subject      | Containerization and DevOps Lab |

## Objective

To understand the relationship between `docker run` (imperative) and Docker Compose (declarative), compare their syntax and use cases, and deploy single-container and multi-container applications using each method.

## Theory / Concepts Covered

**Docker Run** creates and starts containers using explicit CLI flags. **Docker Compose** uses a YAML file to define services, networks, and volumes declaratively. Compose simplifies multi-container orchestration, enables version-controlled infrastructure, and supports scaling.

## Tools & Technologies Used

- Docker Engine, Docker Compose
- Nginx (Alpine), WordPress, MySQL 5.7
- Node.js 18, PostgreSQL 15, Python 3.11

## Files in this Lab

| File/Folder    | Description                                      |
|----------------|--------------------------------------------------|
| README.md      | This experiment documentation                    |
| screenshots/   | Output screenshots from deployment tasks         |

## Experiment Steps

### Task 1: Single Container — Nginx

**Step 1: Run Nginx Using Docker Run**

```bash
docker run -d --name lab-nginx -p 8081:80 -v $(pwd)/html:/usr/share/nginx/html nginx:alpine
```

<img width="1217" height="180" alt="Docker Run Nginx" src="https://github.com/user-attachments/assets/98d9867f-eb36-450b-8c9f-11f810d2b8ed" />

Verify:

```bash
docker ps
```

<img width="2020" height="150" alt="Docker PS" src="https://github.com/user-attachments/assets/2ec0d241-e572-4bc1-9e14-a98e77895f04" />

Browser output:

<img width="1600" height="152" alt="Browser Output" src="https://github.com/user-attachments/assets/7195a486-5bdf-4e49-b653-ef4d4a6dc208" />

**Step 2: Run Same Setup Using Docker Compose**

```yaml
version: '3.8'
services:
  nginx:
    image: nginx:alpine
    container_name: lab-nginx
    ports:
      - "8081:80"
    volumes:
      - ./html:/usr/share/nginx/html
```

```bash
docker compose up -d
```

<img width="1217" height="248" alt="Docker Compose Up" src="https://github.com/user-attachments/assets/ccd41673-318f-48c3-9628-9f7ad2bd54f9" />

### Task 2: Multi-Container — WordPress + MySQL

**Part A: Using Docker Run**

```bash
docker network create wp-net
docker run -d --name mysql --network wp-net \
  -e MYSQL_ROOT_PASSWORD=${MYSQL_ROOT_PASSWORD} -e MYSQL_DATABASE=wordpress mysql:5.7
```

<img width="1225" height="854" alt="MySQL Container" src="https://github.com/user-attachments/assets/d55dffd4-2da3-4ca6-9906-92af462e7fb5" />

```bash
docker run -d --name wordpress --network wp-net -p 8082:80 \
  -e WORDPRESS_DB_HOST=mysql -e WORDPRESS_DB_PASSWORD=${MYSQL_ROOT_PASSWORD} wordpress:latest
```

<img width="1223" height="906" alt="WordPress Container" src="https://github.com/user-attachments/assets/692a20de-d6db-4506-aab0-9c4eae1e70d8" />

WordPress installation page:

<img width="1226" height="729" alt="WordPress Setup" src="https://github.com/user-attachments/assets/9f18af90-df76-4c65-a008-dfef72de0f2a" />

<img width="942" height="610" alt="WordPress Running" src="https://github.com/user-attachments/assets/05558d8d-5a59-47dc-a15b-e73729a3e900" />

**Part B: Using Docker Compose**

```yaml
version: '3.8'
services:
  mysql:
    image: mysql:5.7
    environment:
      MYSQL_ROOT_PASSWORD: ${MYSQL_ROOT_PASSWORD}
      MYSQL_DATABASE: wordpress
    volumes:
      - mysql_data:/var/lib/mysql
  wordpress:
    image: wordpress:latest
    ports:
      - "8082:80"
    environment:
      WORDPRESS_DB_HOST: mysql
      WORDPRESS_DB_PASSWORD: ${MYSQL_ROOT_PASSWORD}
    depends_on:
      - mysql
volumes:
  mysql_data:
```

<img width="820" height="1196" alt="Compose File" src="https://github.com/user-attachments/assets/0810f244-ea99-46d0-9783-3c43117b3aba" />

WordPress via Compose:

<img width="1216" height="674" alt="WordPress Compose" src="https://github.com/user-attachments/assets/1430909d-80db-41c8-8fc4-48cb7f559761" />

### Task 3: Conversion Exercise — Volume + Network

<img width="1212" height="1232" alt="Conversion Exercise" src="https://github.com/user-attachments/assets/67cae626-0a07-4bca-b38a-297c2268336e" />

### Comparison: Docker Run vs Docker Compose

<img width="668" height="411" alt="Comparison Table" src="https://github.com/user-attachments/assets/8f476ddf-2860-427a-88d7-172ff0cf5e19" />

## Expected Output / Results

- Nginx at `http://localhost:8081`, WordPress at `http://localhost:8082`
- Both approaches produce identical results; Compose is cleaner for multi-container setups

## Key Learnings / Observations

- Docker Compose simplifies multi-container management with a single YAML file
- `depends_on` ensures proper service startup order
- Compose configs are version-controllable and reproducible
- `docker compose down -v` removes volumes; without `-v` preserves them
- Each `docker run` flag maps systematically to a Compose key

## References

- [Docker Compose Documentation](https://docs.docker.com/compose/)
- [Docker Run Reference](https://docs.docker.com/reference/cli/docker/container/run/)
- [WordPress Docker Hub](https://hub.docker.com/_/wordpress)
