# ☁️ Project 1 - Cloud Cost Optimizer & Remediation Engine (V2)

---

## 🎯 The Problem & Approach

The core objective of **FinOps** is to maximize cloud efficiency by identifying and decommissioning orphaned or heavily underutilized resources. 

To accomplish this rapidly, we took an **API-first "Vibe Coding"** approach:
- We designed a robust **FastAPI** backend to orchestrate the remediation endpoints.
- We utilized **SQLite** and a dynamic Mock CSV generator to simulate a multi-cloud environment safely.
- We exposed the workflow via an interactive **Streamlit Dashboard**.

> *"Optimize infrastructure without the friction of live cloud permissions during development."*

![Dashboard Snapshot](snapshot/dashboard.png)

---

## 🏗️ Architecture: The Strategy Pattern

As our remediation engine evolved to support multiple cloud providers, we moved away from a monolithic, procedural script. 

Instead, we implemented the **Provider Modularity Strategy Pattern**:
- **`CloudProvider` Base Interface**: Defines the contract for CLI generation.
- **Provider Modules (`aws.py`, `gcp.py`, `azure.py`)**: Dedicated handlers for specific cloud logic (e.g., `aws ec2 terminate-instances` vs `gcloud compute instances delete`).
- **`ProviderFactory`**: Dynamically routes the optimizer engine to the correct logic class based on the data stream's `cloud_provider` string.

---

## 🔐 Business Logic & Security

Cost optimization is dangerous if unchecked. We instituted two major safety gates:

1. **90-Day Time-Based Waste Logic**:
   The engine's core rules evaluate an `idle_days` metric. A resource is only flagged as waste—and a recommendation generated—if it has been *unattached* or *stopped* for **more than 3 months (90 days)**.

2. **X-API-Key Authentication**:
   While GET endpoints (metrics, recommendations) remain open for visibility, executing a decommission command is highly privileged. The `POST /remediate/{id}` endpoint is secured via an injected FastAPI Dependency that strictly validates an `X-API-Key` before allowing the CLI command to execute.

![Remediation Snapshot](snapshot/remediation.png)

---

## 🤖 The Vibe Coding Experience

> **100% AI-Generated. Zero Manual Edits.**

This entire application—from the SQLite database layer, to the FastAPI endpoints, to the multi-cloud Strategy Pattern, and the interactive Streamlit UI—was managed entirely through **prompt orchestration**. The codebase was constructed autonomously by the AI acting as Lead Architect.

---

## ✅ Cloud Decommissioning Confirmation

In adherence to the challenge requirements, **zero live cloud resources were provisioned, exposed, or at risk**. 

Because we built the MVP leveraging a local **SQLite** database and a robust Python-based mock data generator, we successfully proved the logic and CLI generation architecture without ever needing active AWS, GCP, or Azure account credentials. 
