# DevSecOps CI/CD Pipeline on AWS

An end-to-end DevSecOps pipeline that builds, scans and deploys a containerised application to Kubernetes on Amazon EKS, with all AWS infrastructure provisioned through Terraform.

## Tech Stack

| Area | Tools |
|---|---|
| Cloud | AWS |
| Infrastructure as Code | Terraform |
| CI/CD | Jenkins |
| Code Quality & Security | SonarQube, Trivy |
| Containers | Docker |
| Orchestration | Kubernetes (Amazon EKS) |
| Version Control | Git |

## Pipeline Flow

```
Git push
   │
   ▼
Jenkins pulls the code
   │
   ▼
SonarQube ── code quality and vulnerability scan
   │
   ▼
Docker ── builds the application image
   │
   ▼
Trivy ── scans the image for vulnerabilities
   │
   ▼
Container registry ── image is pushed
   │
   ▼
Amazon EKS ── application is deployed to Kubernetes
```

All AWS infrastructure is provisioned with Terraform.

## What This Project Covers

- **Infrastructure as Code:** AWS infrastructure provisioned with Terraform for repeatable, consistent environments
- **CI/CD automation:** Jenkins pipeline automating the build, test and deployment stages
- **Shift-left security:** SonarQube and Trivy integrated into the pipeline, so code and images are scanned before deployment
- **Kubernetes on EKS:** containerised deployment, exploring high availability and scalability patterns
- **Fewer manual errors:** pipeline automation replaces manual deployment steps

## Project Structure

<!-- Update this to match the actual folders in this repo -->
```
.
├── terraform/      # AWS infrastructure (Terraform)
├── Jenkinsfile     # CI/CD pipeline definition
├── Dockerfile      # Application image
└── k8s/            # Kubernetes manifests
```

## Author

**Mihir Verma**, DevOps & Cloud Engineer
[LinkedIn](https://www.linkedin.com/in/verma-mihir/)
