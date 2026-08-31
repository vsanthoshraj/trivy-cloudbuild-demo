# 🛡️ Enterprise DevSecOps CI/CD Pipeline: GCP Cloud Build, Trivy Security Scanning & Serverless Cloud Run

[![Build Status](https://img.shields.io/badge/GCP%20Cloud%20Build-Passed-107C41?style=for-the-badge&logo=googlecloud)](https://cloud.google.com/build)
[![Security Scan](https://img.shields.io/badge/Trivy-Container%20Secured-0052CC?style=for-the-badge&logo=aquasec)](https://trivy.dev/)
[![Deployment](https://img.shields.io/badge/Google%20Cloud%20Run-Serverless-4285F4?style=for-the-badge&logo=googlecloud)](https://cloud.google.com/run)
[![Python](https://img.shields.io/badge/Python-3.12--slim-3776AB?style=for-the-badge&logo=python)](https://www.python.org/)
[![Docker](https://img.shields.io/badge/Docker-Containerized-2496ED?style=for-the-badge&logo=docker)](https://www.docker.com/)

---

## 📌 Executive Summary & Resume Highlight

This project demonstrates a production-grade **DevSecOps Shift-Left Security Pipeline** built on **Google Cloud Platform (GCP)**. It integrates automated container security scanning directly into the CI/CD deployment workflow using **Aqua Security Trivy**, **GCP Cloud Build**, **GCP Artifact Registry**, and **Google Cloud Run**.

> **Resume Impact Statement:**  
> *"Architected and deployed an automated container DevSecOps pipeline using GCP Cloud Build and Aqua Security Trivy, enforcing zero-trust container security policies and vulnerability gating (CVE mitigation) prior to deploying serverless microservices to Google Cloud Run."*

---

## 🏗️ Architecture & DevSecOps Workflow

```
 ┌────────────────┐     ┌─────────────────────┐     ┌────────────────────────────┐
 │  Developer     │     │   GCP Cloud Build   │     │   GCP Artifact Registry    │
 │  Git Commit    ├────►│  Trigger Execution  ├────►│  Store OCI Container Image │
 └────────────────┘     └──────────┬──────────┘     └──────────────┬─────────────┘
                                   │                               │
                                   ▼                               │
                        ┌─────────────────────┐                    │
                        │ Aqua Security Trivy │◄───────────────────┘
                        │ Container CVE Scan  │
                        └──────────┬──────────┘
                                   │
                     ┌─────────────┴─────────────┐
                     │                           │
            [Critical Vulnerability?]            │ [Security Audit Clean]
                     │                           │
                     ▼                           ▼
        ❌ Block Deployment Pipeline    🚀 Deploy to GCP Cloud Run
        (Generate JSON Audit Artifact)  (Serve Live Web App & API)
```

### 🧬 Sequence Diagram (Mermaid)

```mermaid
sequenceDiagram
    autonumber
    actor Dev as Cloud/DevOps Engineer
    participant CB as GCP Cloud Build
    participant AR as GCP Artifact Registry
    participant Trivy as Trivy Security Scanner
    participant CR as GCP Cloud Run

    Dev->>CB: Push Code / Trigger Build
    CB->>CB: Step 1: Build Docker Image (python:3.12-slim)
    CB->>AR: Step 2: Push Image ($COMMIT_SHA & latest)
    CB->>Trivy: Step 3: Execute Vulnerability Audit
    Trivy-->>CB: Output /workspace/trivy-report.json
    alt Vulnerability Severity Exceeds Policy
        CB-->>Dev: Pipeline FAILED (Deployment Blocked)
    else Vulnerabilities Acceptable / Passed
        CB->>CR: Step 4: Deploy Container to Serverless Cloud Run
        CR-->>Dev: Service Live (200 OK)
    end
```

---

## ⭐ Key Technical Features

- 🔒 **Shift-Left Vulnerability Scanning**: Scans OS layers and application package dependencies (Python PyPI) for known Common Vulnerabilities and Exposures (CVEs) before artifacts reach production environments.
- 🚀 **Serverless Cloud Run Microservice**: High-performance, auto-scaling Flask microservice backed by Gunicorn WSGI containerization.
- 📊 **Interactive Telemetry Dashboard UI**: Built-in glassmorphism web application displaying real-time security scan audits, severity categorization (Critical, High, Medium, Low), and direct links to NVD CVE databases.
- 📡 **Automated Health & Telemetry Endpoints**: Exposes `/health` (probes for load balancers) and `/api/scan-results` (structured JSON telemetry feed).
- 🏷️ **GCP Enterprise Registry Standards**: Multi-tagging strategy using git `$COMMIT_SHA` and `latest` in GCP Artifact Registry.

---

## 🛠️ Technology Stack

| Domain | Technology | Purpose |
| :--- | :--- | :--- |
| **Cloud Provider** | Google Cloud Platform (GCP) | Hosting infrastructure & CI/CD pipeline |
| **CI/CD Orchestration** | GCP Cloud Build | Automated build, test, scan, and deployment pipeline |
| **Container Security** | Aqua Security Trivy | Static container image CVE scanner & vulnerability audit |
| **Container Registry** | GCP Artifact Registry | Secure Docker OCI container image storage (`asia-south1`) |
| **Serverless Compute** | GCP Cloud Run | Fully managed container runtime environment |
| **Web Framework** | Python 3.12 / Flask | Microservice REST API & security dashboard web UI |
| **WSGI Server** | Gunicorn | Production multi-threaded web server gateway |
| **Containerization** | Docker | Immutable application environment packaging |

---

## 📁 Repository Structure

```
trivy-cloudbuild-demo/
├── app.py                  # Flask web application with health & scan endpoints
├── Dockerfile              # Hardened container definition with Gunicorn WSGI
├── cloudbuild.yaml         # GCP Cloud Build multi-stage pipeline configuration
├── requirements.txt        # Python dependency manifest (Flask, Gunicorn)
├── trivy-report.json       # Generated Trivy vulnerability report artifact
├── templates/
│   └── index.html          # Modern glassmorphism DevSecOps dashboard UI
└── README.md               # Enterprise documentation & resume portfolio guide
```

---

## 🚀 Quickstart & Setup Guide

### 1. Local Development & Docker Execution

#### Prerequisites:
- Python 3.12+
- Docker Engine installed

#### Run locally with Python:
```bash
# Clone the repository
git clone https://github.com/your-username/trivy-cloudbuild-demo.git
cd trivy-cloudbuild-demo

# Install dependencies
pip install -r requirements.txt

# Launch Flask application
python app.py
```
Access the dashboard at `http://localhost:8080`.

#### Build & Run via Docker:
```bash
# Build Docker image
docker build -t trivy-demo-app .

# Run container
docker run -p 8080:8080 trivy-demo-app
```

---

### 2. Manual Container Security Scanning with Trivy

Run Trivy locally to inspect image vulnerabilities before committing:

```bash
# Scan container image and print vulnerability table
trivy image trivy-demo-app

# Generate JSON audit report (matching Cloud Build pipeline output)
trivy image --format json --output trivy-report.json trivy-demo-app
```

---

### 3. Deploying Pipeline on Google Cloud Platform (GCP)

#### Step 3.1: Enable Required GCP Services
```bash
gcloud services enable \
    cloudbuild.googleapis.com \
    artifactregistry.googleapis.com \
    run.googleapis.com
```

#### Step 3.2: Create Artifact Registry Repository
```bash
gcloud artifacts repositories create trivy-demo \
    --repository-format=docker \
    --location=asia-south1 \
    --description="Docker repository for Trivy DevSecOps demo"
```

#### Step 3.3: Configure IAM Permissions for Cloud Build
Ensure the Cloud Build Service Account has permissions to deploy to Cloud Run:
```bash
PROJECT_NUMBER=$(gcloud projects describe $(gcloud config get-value project) --format='value(projectNumber)')

# Grant Cloud Run Admin & Service Account User roles
gcloud projects add-iam-policy-binding $(gcloud config get-value project) \
    --member="serviceAccount:${PROJECT_NUMBER}@cloudbuild.gserviceaccount.com" \
    --role="roles/run.admin"

gcloud iam service-accounts add-iam-policy-binding \
    "${PROJECT_NUMBER}-compute@developer.gserviceaccount.com" \
    --member="serviceAccount:${PROJECT_NUMBER}@cloudbuild.gserviceaccount.com" \
    --role="roles/iam.serviceAccountUser"
```

#### Step 3.4: Submit Cloud Build Execution
```bash
gcloud builds submit --config=cloudbuild.yaml .
```

---

## 🎯 Key Resume Bullet Points (Copy & Paste for Job Applications)

When applying for **DevOps Engineer**, **DevSecOps Specialist**, **Cloud Architect**, or **SRE** roles, include these achievements:

- 🔹 **DevSecOps Integration**: *Implemented automated container image vulnerability scanning in GCP Cloud Build using Aqua Security Trivy, establishing shift-left security governance across CI/CD pipelines.*
- 🔹 **Zero-Trust Container Gating**: *Configured automated vulnerability gating (`HIGH` and `CRITICAL` CVE threshold rules) to prevent compromised container images from pushing to GCP Artifact Registry.*
- 🔹 **Serverless Deployment & Microservice Architecture**: *Built and containerized a Python microservice with Gunicorn WSGI, automating serverless deployment to Google Cloud Run with automated health checks.*
- 🔹 **Security Observability**: *Designed an interactive DevSecOps dashboard UI to visualize real-time CVE audits, telemetry metrics, and container compliance reports.*

---

## 📄 License

Distributed under the **MIT License**. See `LICENSE` for details.
