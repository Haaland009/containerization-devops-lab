# Lab 01 — Comparison of Virtual Machines (VMs) and Containers using Ubuntu and Nginx

## Student Information
| Field        | Details                         |
|--------------|---------------------------------|
| Name         | Lekhit Mehta                    |
| SAP ID       | 500120371                       |
| Batch        | B-3                             |
| Program      | B.Tech CSE (CCVT) — 3rd Year   |
| Subject      | Containerization and DevOps Lab |

## Objective

To study, implement, and compare Virtual Machines (VMs) and Containers by deploying an Ubuntu-based Nginx web server in both environments and analyzing their resource utilization, performance, startup time, and operational characteristics.

## Theory / Concepts Covered

**Virtual Machines (VMs):** A VM emulates a complete physical computer, including its own operating system, kernel, libraries, and hardware drivers. Each VM runs on top of a hypervisor such as VirtualBox. VMs provide strong isolation but consume more resources and have slower startup times.

**Containers:** Containers virtualize at the operating system level. They share the host OS kernel while isolating applications and dependencies in user space. Containers are lightweight, start in seconds, and use resources efficiently.

**WSL (Windows Subsystem for Linux):** A compatibility layer by Microsoft that allows running a Linux environment directly on Windows without a virtual machine. WSL 2 uses a real Linux kernel for better performance.

**Nginx:** A high-performance web server, reverse proxy, and load balancer commonly used in containerized deployments.

## Tools & Technologies Used

- Oracle VirtualBox (v7.x)
- Vagrant (v2.4.9)
- Windows Subsystem for Linux (WSL 2)
- Docker Engine (Docker CLI)
- Ubuntu (22.04 LTS / WSL distribution)
- Nginx web server

## Files in this Lab

| File/Folder    | Description                                                      |
|----------------|------------------------------------------------------------------|
| README.md      | This experiment documentation                                    |
| screenshots/   | Output screenshots from VM and container deployment              |

## Experiment Steps

### Part A: Virtual Machine Setup (Using VirtualBox & Vagrant)

#### Step 1: Install VirtualBox

Download from [virtualbox.org](https://www.virtualbox.org), run installer with default settings, and restart if prompted.

![VirtualBox Website](screenshots/virtualbox.png)

![Download VirtualBox](screenshots/downloadvirtualbox.png)

#### Step 2: Install Vagrant

Download from [vagrantup.com](https://www.vagrantup.com), install using default options.

![Vagrant Website](screenshots/Vagrant.png)

Verify installation:
```bash
vagrant --version
# Output: Vagrant 2.4.9
```

#### Step 3: Create Ubuntu VM using Vagrant

```bash
mkdir vm-lab
cd vm-lab
vagrant init ubuntu/jammy64
vagrant up
```

![Vagrant Up](screenshots/Vagrantup.png)

#### Step 4: Access the VM via SSH

```bash
vagrant ssh
```

![Vagrant SSH](screenshots/Vagrantssh.png)

#### Step 5: Install Nginx inside the VM

```bash
sudo apt update
sudo apt install -y nginx
sudo systemctl start nginx
```

![Install NGINX](screenshots/InstallNGINX.png)

#### Step 6: Verify Nginx in the VM

```bash
curl localhost
```

![Verify NGINX](screenshots/Verifynginx.png)

The Nginx default HTML page confirms successful deployment.

#### Step 7: Stop and Remove the VM

```bash
vagrant halt
vagrant destroy
```

![Stop and Remove VM](screenshots/stopremovevm.png)

### Part B: Container Setup using Docker inside WSL

#### Step 1: Install WSL and Ubuntu

```bash
wsl --install
wsl --install -d Ubuntu
```

#### Step 2: Install Docker Engine inside WSL

```bash
sudo apt update
sudo apt install -y docker.io
sudo systemctl start docker
sudo usermod -aG docker $USER
```

#### Step 3: Run Nginx Container

```bash
docker pull nginx
docker run -d -p 8080:80 --name nginx-container nginx
```

#### Step 4: Verify Nginx Container

```bash
curl localhost:8080
```

Nginx default page confirms container deployment.

### Resource Observation

**VM Commands:** `free -h`, `htop`, `systemd-analyze`

**Container Commands:** `docker stats`, `free -h`

## Expected Output / Results

- VirtualBox VM running Ubuntu with Nginx accessible via `curl localhost`
- Docker container running Nginx accessible at `http://localhost:8080`
- Both environments serve the default Nginx welcome page
- Containers demonstrate significantly faster startup and lower resource usage compared to VMs

## Key Learnings / Observations

- Containers start in seconds while VMs take minutes to boot, demonstrating the efficiency of OS-level virtualization.
- Containers share the host kernel and use far less memory and disk space compared to full VMs.
- VMs provide stronger isolation since each VM runs its own kernel, making them suitable for multi-tenant environments.
- Docker simplifies container lifecycle management with intuitive CLI commands.
- Vagrant abstracts VM provisioning, but the overhead of running a full OS remains significant.
- For modern cloud-native and DevOps workflows, containers are the preferred choice due to speed and efficiency.

## References

- [VirtualBox Documentation](https://www.virtualbox.org/wiki/Documentation)
- [Vagrant Documentation](https://developer.hashicorp.com/vagrant/docs)
- [Docker Official Documentation](https://docs.docker.com/)
- [Nginx Official Documentation](https://nginx.org/en/docs/)
- [WSL Documentation](https://learn.microsoft.com/en-us/windows/wsl/)
