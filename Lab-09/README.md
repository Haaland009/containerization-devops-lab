# Lab 09 — Ansible: Configuration Management and Automation

## Student Information
| Field        | Details                         |
|--------------|---------------------------------|
| Name         | Lekhit Mehta                    |
| SAP ID       | 500120371                       |
| Batch        | B-3                             |
| Program      | B.Tech CSE (CCVT) — 3rd Year   |
| Subject      | Containerization and DevOps Lab |

## Objective

To understand and implement Ansible as an agentless configuration management tool by setting up SSH-based communication with Docker containers as managed nodes, creating inventory files, and running playbooks to automate server configuration.

## Theory / Concepts Covered

**Ansible** is an open-source automation tool for configuration management, application deployment, and orchestration. It uses SSH (agentless), YAML-based playbooks, and 3000+ built-in modules.

**Key Concepts:** Control Node, Managed Nodes, Inventory, Playbooks, Modules, Idempotency.

**How Ansible Solves Manual Infrastructure Management:**

<img width="892" height="230" alt="Ansible Architecture" src="https://github.com/user-attachments/assets/ae6a0e34-dd3f-4a98-bbae-cc8f8b23466e" />

<img width="783" height="367" alt="Key Concepts" src="https://github.com/user-attachments/assets/724dc308-6b4f-4928-aa2e-484f336bfbd6" />

## Tools & Technologies Used

- Ansible (pip), Docker Engine
- Ubuntu (Docker SSH server image)
- SSH key-based authentication, YAML

## Files in this Lab

| File/Folder    | Description                                                  |
|----------------|--------------------------------------------------------------|
| README.md      | This experiment documentation                                |
| screenshots/   | Output screenshots from Ansible operations                   |

## Experiment Steps

### Step 1: Install Ansible

```bash
pip install ansible
ansible --version
ansible localhost -m ping
```

### Step 2: Create SSH Key Pair

```bash
ssh-keygen -t rsa -b 4096
cp ~/.ssh/id_rsa.pub .
cp ~/.ssh/id_rsa .
```

<img width="1180" height="140" alt="SSH Key Setup" src="https://github.com/user-attachments/assets/6381eb9a-02f0-469b-ad13-1625a4f170c8" />

### Step 3: Build Docker Image (Ubuntu SSH Server)

```bash
docker build -t ubuntu-server .
```

<img width="1200" height="767" alt="Docker Build" src="https://github.com/user-attachments/assets/1051aa48-543e-4fb6-acad-08f102044647" />

### Step 4: Launch 4 Server Containers

```bash
for i in {1..4}; do
    docker run -d --rm -p 220${i}:22 --name server${i} ubuntu-server
done
```

### Step 5: Create Ansible Inventory

```bash
echo "[servers]" > inventory.ini
for i in {1..4}; do
    docker inspect -f '{{range.NetworkSettings.Networks}}{{.IPAddress}}{{end}}' server${i} >> inventory.ini
done
```

<img width="1198" height="681" alt="Inventory File" src="https://github.com/user-attachments/assets/6a7df640-8828-4529-9e3d-f3814d119c7f" />

### Step 6: Test Connectivity

```bash
ansible all -i inventory.ini -m ping
```

<img width="1185" height="450" alt="Ansible Ping" src="https://github.com/user-attachments/assets/ec3d6813-7384-4e26-ae9b-9344c4e91fa1" />

### Step 7: Run Playbook (`update.yml`)

```yaml
---
- name: Update and configure servers
  hosts: all
  become: yes
  tasks:
    - name: Update apt packages
      apt:
        update_cache: yes
        upgrade: dist
    - name: Install required packages
      apt:
        name: ["vim", "htop", "wget"]
        state: present
    - name: Create test file
      copy:
        dest: /root/ansible_test.txt
        content: "Configured by Ansible on {{ inventory_hostname }}"
```

<img width="1196" height="787" alt="Playbook" src="https://github.com/user-attachments/assets/4ccee2ca-a90f-41fe-a368-6960d35e0692" />

```bash
ansible-playbook -i inventory.ini update.yml
```

<img width="1186" height="378" alt="Playbook Run" src="https://github.com/user-attachments/assets/5d2725b0-3e47-47d8-a4ee-08915bec60c9" />

### Step 8: Verify Changes

```bash
ansible all -i inventory.ini -m command -a "cat /root/ansible_test.txt"
```

<img width="1182" height="353" alt="Verify Ansible" src="https://github.com/user-attachments/assets/9fefb9b3-bc6d-4832-81fe-8b483804d864" />

```bash
for i in {1..4}; do docker exec server${i} cat /root/ansible_test.txt; done
```

<img width="1165" height="447" alt="Docker Exec Verify" src="https://github.com/user-attachments/assets/dc6ccb9c-5c1d-4161-8c7f-2d9fe2c4b116" />

## Expected Output / Results

- All 4 containers respond to Ansible `ping` with `pong`
- Playbook installs packages and creates test files on all servers
- Each server contains `ansible_test.txt` with its unique hostname

## Key Learnings / Observations

- Ansible is agentless — only SSH needed on managed nodes
- Playbooks are idempotent — running twice produces the same result
- Ansible is declarative — describe desired state, not step-by-step
- Docker containers provide a safe environment for Ansible practice
- The `register` + `debug` pattern captures command output for auditing
- Same playbooks scale from 4 containers to 400 servers identically

## References

- [Ansible Official Documentation](https://docs.ansible.com/)
- [Ansible Getting Started](https://docs.ansible.com/ansible/latest/getting_started/)
- [Ansible Modules Index](https://docs.ansible.com/ansible/latest/collections/index.html)
