# Lab 10 — SonarQube: Static Code Analysis

## Student Information
| Field        | Details                         |
|--------------|---------------------------------|
| Name         | Lekhit Mehta                    |
| SAP ID       | 500120371                       |
| Batch        | B-3                             |
| Program      | B.Tech CSE (CCVT) — 3rd Year   |
| Subject      | Containerization and DevOps Lab |

## Objective

To perform static code analysis on a Java application using SonarQube to automatically detect bugs, security vulnerabilities, and code smells — and understand how SonarQube integrates into a CI/CD pipeline.

## Theory / Concepts Covered

**SonarQube** is an open-source platform that automatically scans source code for bugs, security vulnerabilities, and maintainability issues without running the code (static analysis).

**Key Terms:**

<img width="708" height="367" alt="Key Terms" src="https://github.com/user-attachments/assets/11377b04-70b9-42b9-98ab-284e54587d59" />

**Lab Architecture:**
```
Source Code → Sonar Scanner → SonarQube Server (port 9000) → PostgreSQL Database
```

## Tools & Technologies Used

- SonarQube (Docker container, port 9000)
- PostgreSQL (database backend)
- Docker & Docker Compose
- Maven (`sonar-maven-plugin 3.9.1.2184`)
- Java (sample application), Sonar Scanner CLI

## Files in this Lab

| File/Folder    | Description                                                  |
|----------------|--------------------------------------------------------------|
| README.md      | This experiment documentation                                |
| screenshots/   | Output screenshots from SonarQube analysis                   |

## Experiment Steps

### Step 1: Start the SonarQube Server

```bash
cd ~/Desktop/exp10
docker-compose up -d
docker-compose logs -f sonarqube
```

Wait for "SonarQube is operational":

<img width="1036" height="763" alt="SonarQube Starting" src="https://github.com/user-attachments/assets/590ff589-baba-422e-829f-3f158f2a7877" />

### Step 2: Open SonarQube Dashboard

Open browser: `http://localhost:9000`  
Default credentials: `admin / admin`

<img width="1023" height="623" alt="SonarQube Dashboard" src="https://github.com/user-attachments/assets/63eaec78-898d-4d08-9fed-944f11d09f72" />

### Step 3: Generate Authentication Token

1. Click user icon → My Account → Security tab
2. Name: `scanner-token` → Generate
3. Copy the token immediately

### Step 4: Sample Java Application

`Calculator.java` with intentional issues:
- Bug: Division by zero
- Code Smell: Unused variable
- Vulnerability: SQL Injection risk
- Code Smell: Duplicated methods
- Bug: Null pointer risk
- Code Smell: Empty catch block

### Step 5: Run the SonarQube Scan

**Option A — Maven Plugin:**
```bash
cd sample-java-app
mvn sonar:sonar -Dsonar.login=$SONAR_TOKEN
```

**Option B — Docker-based Scanner:**
```bash
docker run --rm \
  --network exp10_sonarqube-lab \
  -e SONAR_TOKEN="$SONAR_TOKEN" \
  -v "$(pwd):/usr/src" \
  sonarsource/sonar-scanner-cli \
  -Dsonar.host.url=http://sonarqube:9000 \
  -Dsonar.projectBaseDir=/usr/src \
  -Dsonar.projectKey=sample-java-app
```

### Step 6: View Results

Open: `http://localhost:9000/dashboard?id=sample-java-app`

### Step 7: Jenkins Integration (Reference)

```groovy
pipeline {
    agent any
    stages {
        stage('SonarQube Analysis') {
            steps {
                withSonarQubeEnv('SonarQube') {
                    sh 'mvn clean verify sonar:sonar'
                }
            }
        }
        stage('Quality Gate') {
            steps {
                timeout(time: 5, unit: 'MINUTES') {
                    waitForQualityGate abortPipeline: true
                }
            }
        }
    }
}
```

### Tool Comparison

<img width="966" height="273" alt="Tool Comparison" src="https://github.com/user-attachments/assets/f19384a2-3d0d-4766-82bd-7e7c91557e7f" />

## Expected Output / Results

- SonarQube server running at `http://localhost:9000`
- Scanner detects bugs, vulnerabilities, and code smells
- Dashboard displays detailed analysis with severity levels
- Quality Gate provides automated pass/fail assessment

## Key Learnings / Observations

- Static analysis catches bugs before runtime, reducing debugging time significantly
- SonarQube provides a centralized dashboard for tracking code quality over time
- Quality Gates automate code review by blocking merges when quality drops
- Never hardcode tokens — use environment variables or secrets managers
- SonarQube integrates seamlessly into CI/CD pipelines for continuous inspection
- Fixing issues early (shift-left) prevents technical debt accumulation

## References

- [SonarQube Documentation](https://docs.sonarqube.org/)
- [SonarQube Docker Hub](https://hub.docker.com/_/sonarqube)
- [SonarScanner CLI](https://docs.sonarqube.org/latest/analyzing-source-code/scanners/sonarscanner/)
