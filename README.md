# 🛠️ CloudOps Incident Triage Agent

An agentic AI application that helps cloud engineers investigate simulated production incidents by collecting evidence from multiple sources, generating AI-powered summaries, recommending remediation actions, and producing structured incident reports.

---

## Project Overview

Cloud engineers often spend significant time manually reviewing alerts, logs, metrics, runbooks, and historical incidents before identifying root causes and determining remediation actions.

The CloudOps Incident Triage Agent automates this workflow by:

* Collecting evidence from multiple tools
* Analyzing incident context
* Generating executive summaries using Nebius AI
* Producing management-ready incident updates
* Recommending remediation actions
* Providing a human approval checkpoint
* Generating downloadable incident reports

---

## Demo

The application allows users to:

1. Select a simulated production incident
2. Collect evidence from logs, metrics, runbooks, and historical incidents
3. Generate AI-powered incident summaries using Nebius AI
4. Review recommended actions and likely root causes
5. Generate and download a structured incident report

---

## Agent One-Liner

My agent helps cloud engineers triage simulated production incidents in a Streamlit web application by replacing the manual workflow of reviewing alerts, searching logs, analyzing metrics, consulting runbooks, reviewing historical incidents, and identifying service ownership information.

The agent gathers evidence from multiple tools, generates AI-powered summaries and incident updates using Nebius AI, recommends remediation actions, and provides a human approval checkpoint before finalizing incident reports.

---

## Tech Stack

* Python 3.11
* Streamlit
* Nebius AI
* OpenAI-Compatible API
* LangChain
* LangGraph (architecture inspiration)
* Pydantic
* Pytest

---

## Architecture

```text
User
 │
 ▼
Streamlit UI
 │
 ▼
Triage Engine
 ├─ Log Search Tool
 ├─ Metrics Lookup Tool
 ├─ Runbook Lookup Tool
 ├─ Incident History Tool
 ├─ Service Owner Tool
 │
 ▼
Nebius AI
 ├─ Executive Summary
 └─ Incident Update
 │
 ▼
Incident Report
```

---

## Features

### Incident Investigation

* Incident selection
* Severity analysis
* Root cause identification
* Historical incident comparison

### Evidence Collection

* Log retrieval
* Metrics analysis
* Runbook retrieval
* Service ownership lookup

### AI Capabilities

* Executive incident summaries
* Management-ready incident updates
* Root cause explanations

### Human-in-the-Loop

* Human approval checkpoint
* Recommendation review
* Safe operational workflow

### Reporting

* Structured incident reports
* Downloadable reports
* Evidence summaries

---

## Screenshots

### Dashboard

![Dashboard](screenshots/dashboard.png)

### AI Summary

![AI Summary](screenshots/ai_summary.png)

### Incident Report

![Incident Report](screenshots/incident_report.png)

---

## Tools Used

* Log Search Tool
* Metrics Lookup Tool
* Runbook Lookup Tool
* Incident History Tool
* Service Owner Tool
* Nebius AI Summary Generator
* Nebius AI Incident Update Generator

---

## Datasets

The project uses synthetic datasets that simulate a realistic Cloud Operations environment.

### Included Datasets

* alerts.csv
* logs.jsonl
* metrics.csv
* incident_history.json
* services.json
* runbooks/

All datasets were created specifically for this project and do not contain production or confidential information.

---

## Nebius AI Integration

The project integrates Nebius AI through OpenAI-compatible APIs.

Nebius AI is used to:

* Generate executive summaries
* Generate management-ready incident updates
* Improve communication quality
* Translate technical findings into business-friendly language

---

## Local Setup

```bash
python -m venv .venv

# Windows
.venv\Scripts\activate

# Linux / macOS
source .venv/bin/activate

python -m pip install --upgrade pip

pip install -e ".[dev]"

streamlit run app.py
```

---

## Environment Variables

Create a `.env` file and configure:

```text
NEBIUS_API_KEY=<your_api_key>
NEBIUS_BASE_URL=https://api.studio.nebius.com/v1/
NEBIUS_MODEL=meta-llama/Llama-3.3-70B-Instruct
```

---

## Future Improvements

* Azure Monitor integration
* AWS CloudWatch integration
* Datadog integration
* Splunk integration
* ServiceNow integration
* Jira integration
* LangGraph workflows
* Persistent memory
* Multi-agent collaboration
* Confidence scoring
* Automated remediation suggestions

---

## Project Deliverables

* Project Documentation
* Streamlit Application
* GitHub Repository
* Video Demonstration

---

## Author

**Kuruvilla Abraham**

Mastering Agentic AI – Week 3 Project
