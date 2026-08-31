# 🛡️ trivy-cloudbuild with Storage Bucket

[![GCP Cloud Build](https://img.shields.io/badge/GCP%20Cloud%20Build-Passed-107C41?style=for-the-badge&logo=googlecloud)](https://cloud.google.com/build)
[![Trivy Scanner](https://img.shields.io/badge/Trivy-Vulnerability%20Gate-0052CC?style=for-the-badge&logo=aquasec)](https://trivy.dev/)
[![Cloud Storage](https://img.shields.io/badge/GCP%20Cloud%20Storage-Artifact%20Bucket-4285F4?style=for-the-badge&logo=googlecloudstorage)](https://cloud.google.com/storage)
[![Cloud Run](https://img.shields.io/badge/GCP%20Cloud%20Run-Serverless-4285F4?style=for-the-badge&logo=googlecloud)](https://cloud.google.com/run)
[![Docker](https://img.shields.io/badge/Docker-Containerized-2496ED?style=for-the-badge&logo=docker)](https://www.docker.com/)

An automated **DevSecOps CI/CD Pipeline** built on Google Cloud Platform (GCP). It integrates container security scanning via **Aqua Security Trivy**, stores security audit reports in a **Google Cloud Storage (GCS) Bucket**, and deploys a serverless Python microservice to **GCP Cloud Run**.

---

## 📌 Executive Summary

> **Resume Highlight:**  
> *"Architected an automated DevSecOps CI/CD pipeline using GCP Cloud Build and Trivy, enforcing zero-trust container security scans, archiving JSON audit reports to Google Cloud Storage Buckets, and deploying serverless microservices to Google Cloud Run."*

---

## 🏗️ Architecture & DevSecOps Workflow

```
┌─────────────┐     ┌─────────────────┐     ┌──────────────────────┐
│ Git Commit  ├────►│ GCP Cloud Build ├────►│ GCP Artifact Registry│
└─────────────┘     └────────┬────────┘     └──────────┬───────────┘
                             │                         │
                             ▼                         │
                   ┌───────────────────┐               │
                   │ Aqua Trivy Scanner│◄──────────────┘
                   └─────────┬─────────┘
                             │
            ┌────────────────┴────────────────┐
            │                                 │
            ▼                                 ▼
┌──────────────────────┐           ┌────────────────────┐
│  GCP Storage Bucket  │           │   GCP Cloud Run    │
│ Archive trivy-report │           │ Serverless Service │
└──────────────────────┘           └────────────────────┘
```

```mermaid
sequenceDiagram
    autonumber
    actor Dev as Cloud/DevOps Engineer
    participant CB as GCP Cloud Build
    participant AR as GCP Artifact Registry
    participant Trivy as Trivy Security Scanner
    participant GCS as GCP Cloud Storage Bucket
    participant CR as GCP Cloud Run

    Dev->>CB: Push Code / Trigger Build
    CB->>CB: Step 1: Build Docker Container Image
    CB->>AR: Step 2: Push Image ($COMMIT_SHA & latest)
    CB->>Trivy: Step 3: Run Vulnerability Audit
    Trivy-->>CB: Output /workspace/trivy-report.json
    CB->>GCS: Step 4: Archive trivy-report.json to Storage Bucket
    CB->>CR: Step 5: Deploy Service to Cloud Run
    CR-->>Dev: Microservice Live (200 OK)
```

---

## ⭐ Key Technical Features

- 🔒 **Shift-Left Container Security**: Automated Trivy vulnerability auditing for OS packages and application dependencies before production deployment.
- 📦 **GCP Cloud Storage (GCS) Archiving**: Automatically stores structured `trivy-report.json` artifacts in GCS buckets for security compliance and audit retention.
- 🚀 **Serverless Cloud Run Compute**: Production-grade Flask microservice powered by multi-threaded Gunicorn WSGI.
- 📊 **DevSecOps Dashboard UI**: Glassmorphism web application displaying real-time scan metrics, severity breakdowns, and CVE references.

---

## 🛠️ Tech Stack

| Technology | Purpose |
| :--- | :--- |
| **GCP Cloud Build** | CI/CD automation & pipeline orchestration |
| **Aqua Security Trivy** | Container vulnerability & CVE scanner |
| **GCP Cloud Storage** | Persistent security scan report & build artifact bucket |
| **GCP Artifact Registry** | Secure OCI container image repository (`asia-south1`) |
| **GCP Cloud Run** | Serverless microservice execution platform |
| **Python / Flask** | Application REST API & Security Dashboard UI |

---

## 📁 Repository Structure

```
trivy-cloudbuild/
├── app.py                  # Flask application (Dashboard, /health, /api/scan-results)
├── Dockerfile              # Production Gunicorn container definition
├── cloudbuild.yaml         # CI/CD pipeline with Trivy & GCS bucket steps
├── requirements.txt        # Python dependencies (Flask, Gunicorn)
├── trivy-report.json       # Security scan audit report artifact
├── templates/
│   └── index.html          # DevSecOps telemetry dashboard web UI
└── README.md               # Documentation & setup guide
```

---

## 🚀 Setup & Deployment Guide

### 1. Local Setup

```bash
# Clone repository
git clone https://github.com/vsanthoshraj/trivy-cloudbuild-demo.git
cd trivy-cloudbuild-demo

# Install dependencies & run locally
pip install -r requirements.txt
python app.py
```
Open `http://localhost:8080` to access the live dashboard.

---

### 2. GCP Infrastructure Setup

```bash
# 1. Enable required GCP APIs
gcloud services enable cloudbuild.googleapis.com artifactregistry.googleapis.com storage.googleapis.com run.googleapis.com

# 2. Create Artifact Registry repository
gcloud artifacts repositories create trivy-demo \
    --repository-format=docker \
    --location=asia-south1 \
    --description="Docker repository for Trivy demo"

# 3. Create GCP Cloud Storage Bucket for Trivy reports
gsutil mb -l asia-south1 gs://$(gcloud config get-value project)-trivy-reports

# 4. Configure IAM permissions for Cloud Build
PROJECT_NUMBER=$(gcloud projects describe $(gcloud config get-value project) --format='value(projectNumber)')

gcloud projects add-iam-policy-binding $(gcloud config get-value project) \
    --member="serviceAccount:${PROJECT_NUMBER}@cloudbuild.gserviceaccount.com" \
    --role="roles/run.admin"

gcloud iam service-accounts add-iam-policy-binding \
    "${PROJECT_NUMBER}-compute@developer.gserviceaccount.com" \
    --member="serviceAccount:${PROJECT_NUMBER}@cloudbuild.gserviceaccount.com" \
    --role="roles/iam.serviceAccountUser"
```

---

### 3. Run Pipeline via Cloud Build

```bash
gcloud builds submit --config=cloudbuild.yaml .
```

---

## 🎯 Resume Bullet Points

- 🔹 **DevSecOps Pipeline**: *Built an automated CI/CD pipeline using GCP Cloud Build and Trivy to scan container images for vulnerabilities prior to deployment.*
- 🔹 **Storage Bucket Artifact Archiving**: *Configured automated archiving of Trivy JSON audit reports to Google Cloud Storage Buckets (`GCS`) for security compliance and tracking.*
- 🔹 **Serverless Compute**: *Containerized Python microservices using Docker and Gunicorn, automating serverless deployment to Google Cloud Run.*
- 🔹 **Security Telemetry Dashboard**: *Designed a glassmorphism web UI to visualize real-time CVE metrics, severity breakdown, and service health status.*

---

## 📄 License

Distributed under the **MIT License**.
