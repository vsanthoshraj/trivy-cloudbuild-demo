# 🛡️ trivy-cloudbuild

> **Automated DevSecOps Pipeline with GCP Cloud Build, Trivy Security Scanning, GCP Cloud Storage Audit Archiving, and Serverless Cloud Run**

[![GCP Cloud Build](https://img.shields.io/badge/GCP%20Cloud%20Build-Passed-107C41?style=for-the-badge&logo=googlecloud)](https://cloud.google.com/build)
[![Trivy Security](https://img.shields.io/badge/Trivy-Container%20Secured-0052CC?style=for-the-badge&logo=aquasec)](https://trivy.dev/)
[![Cloud Storage](https://img.shields.io/badge/GCP%20Storage%20Bucket-Archived-FF6F00?style=for-the-badge&logo=googlecloud)](https://cloud.google.com/storage)
[![Cloud Run](https://img.shields.io/badge/GCP%20Cloud%20Run-Serverless-4285F4?style=for-the-badge&logo=googlecloud)](https://cloud.google.com/run)
[![Python](https://img.shields.io/badge/Python-3.12--slim-3776AB?style=for-the-badge&logo=python)](https://www.python.org/)

---

## 📌 Project Overview & Resume Value

`trivy-cloudbuild` is an enterprise-grade **DevSecOps Shift-Left Security Pipeline** built on **Google Cloud Platform (GCP)**. It automates container vulnerability scanning during CI/CD, archives audit reports into a **GCP Cloud Storage Bucket**, and deploys verified microservices to **Google Cloud Run**.

> 💡 **Resume Highlight:**  
> *"Engineered an automated DevSecOps CI/CD pipeline in GCP Cloud Build using Aqua Security Trivy, enforcing vulnerability gating and archiving container security audit reports in Google Cloud Storage prior to serverless Cloud Run deployment."*

---

## 🏗️ DevSecOps Pipeline Architecture

```
                               ┌──────────────────────────┐
                               │  Developer Git Commit    │
                               └────────────┬─────────────┘
                                            │
                                            ▼
                               ┌──────────────────────────┐
                               │     GCP Cloud Build      │
                               └──────┬─────────────┬─────┘
                                      │             │
              ┌───────────────────────┘             └──────────────────────┐
              ▼                                                            ▼
  ┌───────────────────────┐                                    ┌───────────────────────┐
  │ Docker Container      │                                    │ Aqua Security Trivy   │
  │ Image Build           │                                    │ Vulnerability Scan    │
  └───────────┬───────────┘                                    └───────────┬───────────┘
              │                                                            │
              ▼                                                            ▼
  ┌───────────────────────┐                                    ┌───────────────────────┐
  │ GCP Artifact          │                                    │ Archive Scan Report   │
  │ Registry              │                                    │ to GCS Storage Bucket │
  └───────────────────────┘                                    └───────────┬───────────┘
                                                                           │
                                                                           ▼
                                                               ┌───────────────────────┐
                                                               │ Deploy to Serverless  │
                                                               │ GCP Cloud Run         │
                                                               └───────────────────────┘
```

### 🧬 Sequence Flow Diagram

```mermaid
sequenceDiagram
    autonumber
    actor Dev as Cloud / DevSecOps Engineer
    participant CB as GCP Cloud Build
    participant AR as GCP Artifact Registry
    participant Trivy as Trivy Security Scanner
    participant GCS as GCP Cloud Storage Bucket
    participant CR as GCP Cloud Run

    Dev->>CB: Trigger Build (git push)
    CB->>CB: 1. Build Docker Image (python:3.12-slim)
    CB->>AR: 2. Push Image to Artifact Registry
    CB->>Trivy: 3. Run Trivy Vulnerability Audit
    Trivy-->>CB: Output /workspace/trivy-report.json
    CB->>GCS: 4. Upload Report to gs://$PROJECT_ID-trivy-reports
    alt Vulnerability Policy Violated (HIGH / CRITICAL)
        CB-->>Dev: ❌ Build Failed & Blocked
    else Policy Compliance Passed
        CB->>CR: 5. Deploy Container to Cloud Run
        CR-->>Dev: 🚀 Microservice Live (200 OK)
    end
```

---

## ⭐ Core Features

- 🛡️ **Shift-Left Container Security**: Scans OS packages and application dependencies for CVEs inside GCP Cloud Build.
- 📦 **GCP Cloud Storage Bucket Archiving**: Automatically stores timestamped JSON scan report artifacts in `gs://$PROJECT_ID-trivy-reports` for audit compliance.
- 🚀 **Serverless Cloud Run Deployment**: Production Python microservice containerized with Gunicorn multi-threaded WSGI.
- 📊 **Interactive Telemetry Dashboard UI**: Modern glassmorphism web application displaying vulnerability breakdowns, NVD CVE links, and `/health` probe endpoints.
- 🏷️ **Artifact Registry Multi-Tagging**: Tags container images with `$COMMIT_SHA` and `latest` in `asia-south1`.

---

## 📁 Repository Structure

```
trivy-cloudbuild/
├── app.py                  # Flask web application with health & scan API endpoints
├── Dockerfile              # Production container definition (Python 3.12-slim + Gunicorn)
├── cloudbuild.yaml         # GCP Cloud Build pipeline (Build ➔ Scan ➔ GCS Archive ➔ Deploy)
├── requirements.txt        # Python production dependencies (Flask, Gunicorn)
├── trivy-report.json       # Sample Trivy vulnerability report artifact
├── templates/
│   └── index.html          # DevSecOps telemetry dashboard web UI
├── .gitignore              # Ignored files manifest
└── README.md               # Project documentation
```

---

## 🚀 Setup & Deployment Guide

### 1. Local Execution & Testing

```bash
# Clone the repository
git clone https://github.com/vsanthoshraj/trivy-cloudbuild.git
cd trivy-cloudbuild

# Install dependencies
pip install -r requirements.txt

# Run application locally
python app.py
```
Open `http://localhost:8080` in your browser.

---

### 2. Manual Trivy Scan Execution

```bash
# Build local Docker image
docker build -t trivy-cloudbuild:latest .

# Run Trivy vulnerability scan
trivy image --severity HIGH,CRITICAL --format json --output trivy-report.json trivy-cloudbuild:latest
```

---

### 3. Deploying on Google Cloud Platform (GCP)

#### Step 3.1: Enable Required GCP APIs
```bash
gcloud services enable \
    cloudbuild.googleapis.com \
    artifactregistry.googleapis.com \
    storage.googleapis.com \
    run.googleapis.com
```

#### Step 3.2: Create GCP Cloud Storage Bucket & Artifact Registry
```bash
# Create Cloud Storage Bucket for Trivy security reports
gcloud storage buckets create gs://$(gcloud config get-value project)-trivy-reports \
    --location=asia-south1

# Create Artifact Registry for Docker images
gcloud artifacts repositories create trivy-demo \
    --repository-format=docker \
    --location=asia-south1 \
    --description="Docker repository for trivy-cloudbuild"
```

#### Step 3.3: Configure Cloud Build IAM Permissions
```bash
PROJECT_NUMBER=$(gcloud projects describe $(gcloud config get-value project) --format='value(projectNumber)')

# Grant Storage Admin & Cloud Run Admin roles to Cloud Build
gcloud projects add-iam-policy-binding $(gcloud config get-value project) \
    --member="serviceAccount:${PROJECT_NUMBER}@cloudbuild.gserviceaccount.com" \
    --role="roles/storage.admin"

gcloud projects add-iam-policy-binding $(gcloud config get-value project) \
    --member="serviceAccount:${PROJECT_NUMBER}@cloudbuild.gserviceaccount.com" \
    --role="roles/run.admin"

gcloud iam service-accounts add-iam-policy-binding \
    "${PROJECT_NUMBER}-compute@developer.gserviceaccount.com" \
    --member="serviceAccount:${PROJECT_NUMBER}@cloudbuild.gserviceaccount.com" \
    --role="roles/iam.serviceAccountUser"
```

#### Step 3.4: Execute GCP Cloud Build Pipeline
```bash
gcloud builds submit --config=cloudbuild.yaml .
```

---

## 🎯 Resume Bullet Points

- 🔹 **DevSecOps Pipeline Architecture**: *Built an automated DevSecOps CI/CD pipeline using GCP Cloud Build and Trivy, scanning 100% of container images for CVEs prior to production release.*
- 🔹 **Cloud Audit Compliance**: *Automated security report artifact archiving to GCP Cloud Storage buckets (`gs://...`), establishing historical compliance tracking for container vulnerabilities.*
- 🔹 **Serverless Cloud Run Deployment**: *Containerized a Python WSGI microservice with Gunicorn, automating zero-downtime deployments to serverless Google Cloud Run.*
- 🔹 **Security Telemetry Dashboard**: *Developed a modern web telemetry dashboard rendering real-time Trivy scan audits, health probes, and API endpoints.*

---

## 📜 License

This project is licensed under the **MIT License**.
