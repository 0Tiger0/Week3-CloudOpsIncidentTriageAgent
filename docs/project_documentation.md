# CloudOps Incident Triage Agent

## 1. Project Overview

The CloudOps Incident Triage Agent is an agentic AI application designed to assist cloud engineers and IT operations teams with incident investigation and triage. The application simulates a real-world Cloud Operations workflow by collecting evidence from multiple data sources, analyzing incident context, and generating AI-powered summaries and incident updates.

The system combines structured operational data, historical incident records, troubleshooting runbooks, service ownership information, and AI-generated insights to help users quickly understand production issues and determine appropriate remediation actions.

The application is built using Streamlit for the user interface and Python for the backend services. The agent uses multiple tools to retrieve logs, metrics, runbook guidance, historical incidents, and service ownership details. These tools are orchestrated through a central triage engine that produces a unified incident analysis.

The project also integrates Nebius AI to generate executive summaries and management-ready incident updates, making the solution more useful for both technical teams and business stakeholders.

The primary goal of the project is to demonstrate how agentic AI systems can automate repetitive investigation tasks, improve incident response efficiency, and provide actionable insights while keeping a human-in-the-loop for final decision making.

## 2. Problem Statement

Cloud engineers and IT operations teams often spend significant time manually investigating production incidents. When an alert occurs, engineers typically need to gather information from multiple sources such as monitoring tools, application logs, performance metrics, troubleshooting documentation, historical incidents, and service ownership records.

This process is often repetitive, time-consuming, and dependent on individual experience. Important information may be spread across multiple systems, making it difficult to quickly identify the root cause of an incident and determine the appropriate remediation actions.

The challenge becomes even greater during high-severity incidents where rapid response is critical. Teams must not only investigate technical issues but also communicate status updates to stakeholders and management.

This project addresses these challenges by creating an agentic AI system that automatically gathers evidence from multiple sources, analyzes incident context, generates AI-powered summaries, recommends remediation actions, and produces management-ready incident updates. The solution reduces manual effort, accelerates incident triage, and improves operational efficiency while maintaining human oversight for final decisions.


## 3. Agent One-Liner

My agent helps cloud engineers triage simulated production incidents in a Streamlit web application by replacing the manual workflow of reviewing alerts, searching logs, analyzing metrics, consulting runbooks, reviewing historical incidents, and identifying service ownership information. The agent gathers evidence from multiple tools, generates AI-powered summaries and incident updates using Nebius AI, recommends remediation actions, and provides a human approval checkpoint before finalizing incident reports. The solution is considered successful when an engineer can investigate and understand a simulated incident within a few minutes using a single interface.


## 4. Architecture
### Architecture Diagram

```text
                ┌────────────────────┐
                │     Streamlit UI   │
                └─────────┬──────────┘
                          │
                          ▼
                ┌────────────────────┐
                │   Triage Engine    │
                └─────────┬──────────┘
                          │
      ┌───────────────────┼───────────────────┐
      ▼                   ▼                   ▼
┌────────────┐     ┌────────────┐     ┌────────────┐
│ Log Search │     │ Metrics    │     │ Runbooks   │
└────────────┘     └────────────┘     └────────────┘
      ▼                   ▼                   ▼
┌────────────┐     ┌────────────┐
│ Incident   │     │ Service    │
│ History    │     │ Ownership  │
└────────────┘     └────────────┘
          \            /
           \          /
            ▼        ▼
         ┌───────────────────┐
         │    Nebius AI      │
         └─────────┬─────────┘
                   ▼
         ┌───────────────────┐
         │ Incident Report   │
         │ Executive Update  │
         └───────────────────┘
```

The CloudOps Incident Triage Agent is composed of four major layers:

### 1. User Interface Layer

The user interface is built using Streamlit and provides a centralized dashboard for incident investigation. Users can select a simulated incident, execute triage, review findings, and generate incident reports.

### 2. Agent Tool Layer

The application uses multiple tools to gather evidence from different sources:

* `log_search_tool.py` – Retrieves matching application logs
* `metrics_lookup_tool.py` – Retrieves incident metrics
* `runbook_lookup_tool.py` – Retrieves troubleshooting guidance
* `incident_history_tool.py` – Retrieves similar historical incidents
* `service_owner_tool.py` – Retrieves ownership and escalation information

### 3. Triage Engine Layer

The `triage_engine.py` module acts as the orchestrator of the system. It coordinates tool execution, aggregates evidence, determines likely root causes, generates recommended actions, and prepares incident context for AI analysis.

### 4. AI Analysis Layer

The application integrates Nebius AI through OpenAI-compatible APIs.

AI components include:

* `summary_generator.py` – Generates executive incident summaries
* `incident_update_generator.py` – Generates management-ready incident updates

### High-Level Workflow

Incident Selection
→ Tool Execution
→ Evidence Collection
→ Triage Engine
→ Nebius AI Analysis
→ Human Review
→ Incident Report Generation

The architecture follows an agentic pattern where the system gathers context from multiple tools, performs reasoning, and presents recommendations while keeping a human in control of final decisions.

## 5. Agent Workflow

The CloudOps Incident Triage Agent follows a structured workflow that simulates how a cloud engineer investigates a production incident.

### Step 1: Incident Selection

The user selects a simulated incident from the Streamlit dashboard. Each incident contains information about the affected service and alert type.

### Step 2: Evidence Collection

The agent gathers information from multiple sources:

* Application logs
* Performance metrics
* Troubleshooting runbooks
* Historical incidents
* Service ownership information

### Step 3: Incident Analysis

The Triage Engine aggregates all collected evidence into a unified incident record. The engine identifies similar historical incidents, extracts potential root causes, and determines recommended remediation actions.

### Step 4: AI Reasoning

Nebius AI receives the incident context and generates:

* Executive incident summaries
* Root cause explanations
* Management-ready incident updates

### Step 5: Human Review

The user reviews the agent findings, recommended actions, and generated incident report. A human approval checkpoint ensures that recommendations are reviewed before being accepted.

### Step 6: Report Generation

The system generates a structured incident report containing:

* Incident details
* Metrics
* Log evidence
* Historical incidents
* Root cause analysis
* Recommended actions
* AI-generated summaries

The report can be downloaded and shared with technical teams or management stakeholders.

## 6. Tools Used

The CloudOps Incident Triage Agent uses a collection of specialized tools to gather evidence and support incident investigation.

### 1. Log Search Tool

**File:** `log_search_tool.py`

Purpose:

* Search application logs for a specific service
* Retrieve relevant log entries associated with an incident
* Provide evidence for troubleshooting and root cause analysis

### 2. Metrics Lookup Tool

**File:** `metrics_lookup_tool.py`

Purpose:

* Retrieve incident-related performance metrics
* Provide CPU, memory, latency, error rate, and request count information
* Support incident severity assessment

### 3. Runbook Lookup Tool

**File:** `runbook_lookup_tool.py`

Purpose:

* Retrieve troubleshooting guidance based on alert type
* Provide investigation steps and remediation recommendations
* Standardize incident response procedures

### 4. Incident History Tool

**File:** `incident_history_tool.py`

Purpose:

* Retrieve similar historical incidents
* Identify previous root causes and resolutions
* Improve troubleshooting efficiency through historical context

### 5. Service Owner Tool

**File:** `service_owner_tool.py`

Purpose:

* Retrieve service ownership information
* Identify responsible teams and escalation contacts
* Provide on-call and criticality information

### 6. Nebius AI Summary Generator

**File:** `summary_generator.py`

Purpose:

* Generate executive incident summaries
* Translate technical findings into business-friendly language
* Provide AI-assisted incident analysis

### 7. Nebius AI Incident Update Generator

**File:** `incident_update_generator.py`

Purpose:

* Generate management-ready incident updates
* Summarize business impact and current status
* Improve stakeholder communication during incidents


## 7. Datasets Used

The project uses several synthetic datasets to simulate a realistic Cloud Operations environment. All datasets were created specifically for this project and do not contain any production or confidential information.

### 1. Incident Alerts Dataset

**File:** `alerts.csv`

Purpose:

* Stores simulated production incidents
* Provides service names, alert types, severity levels, and timestamps
* Serves as the starting point for incident triage

Example incidents:

* High CPU utilization
* API 5xx error spikes
* Database latency
* Memory leaks

### 2. Application Logs Dataset

**File:** `logs.jsonl`

Purpose:

* Stores structured log entries for each service
* Provides evidence for incident investigation
* Supports root cause analysis

Fields include:

* Timestamp
* Service
* Log level
* Message

### 3. Metrics Dataset

**File:** `metrics.csv`

Purpose:

* Stores performance metrics associated with incidents
* Provides operational context for severity assessment

Metrics include:

* CPU utilization
* Memory utilization
* Latency
* Error rate
* Request count

### 4. Historical Incident Dataset

**File:** `incident_history.json`

Purpose:

* Stores previously resolved incidents
* Provides historical context for troubleshooting
* Supports root cause identification and remediation recommendations

Fields include:

* Root cause
* Resolution
* Severity
* Resolution time
* Incident date

### 5. Service Ownership Dataset

**File:** `services.json`

Purpose:

* Stores ownership and support information
* Identifies responsible teams and escalation contacts

Fields include:

* Service owner
* Team
* Environment
* On-call contact
* Criticality

### 6. Runbook Dataset

**Directory:** `runbooks/`

Purpose:

* Provides troubleshooting guidance for different incident types
* Standardizes investigation and remediation procedures

Runbooks include:

* High CPU incidents
* API 5xx incidents
* Database latency incidents
* Memory leak incidents


## 8. Nebius AI Integration

The CloudOps Incident Triage Agent integrates Nebius AI using OpenAI-compatible APIs to provide intelligent analysis and incident communication capabilities.

### AI Summary Generation

The application uses the `summary_generator.py` module to generate executive-level incident summaries. The model receives incident context including:

* Service name
* Alert type
* Performance metrics
* Historical incident data
* Likely root cause

The AI model transforms technical evidence into a concise and business-friendly summary that can be quickly understood by engineers, managers, and stakeholders.

### AI Incident Update Generation

The application uses the `incident_update_generator.py` module to generate management-ready incident updates.

The generated updates include:

* Current incident status
* Business impact
* Actions being taken
* Executive-level communication

### Benefits of AI Integration

The use of Nebius AI provides several advantages:

* Faster incident understanding
* Improved communication quality
* Consistent reporting
* Reduced manual effort
* Executive-ready summaries

The AI-generated content complements the agent’s rule-based evidence collection process and helps transform raw operational data into actionable insights.


## 9. Human-in-the-Loop Design

The CloudOps Incident Triage Agent follows a human-in-the-loop approach to ensure that critical operational decisions remain under human control.

Although the agent automates evidence collection, incident analysis, and report generation, it does not perform remediation actions automatically.

### Human Approval Checkpoint

After the agent completes its analysis, the user is presented with:

* Incident findings
* AI-generated summary
* Likely root cause
* Recommended actions

The user must explicitly review these recommendations before accepting them.

### Why Human Review Is Important

Production incidents often require context that may not be available to automated systems. Human operators are responsible for:

* Validating findings
* Confirming root cause assumptions
* Approving remediation actions
* Communicating with stakeholders

### Agent Responsibilities

The agent is responsible for:

* Collecting evidence
* Searching logs
* Reviewing historical incidents
* Retrieving runbooks
* Generating summaries
* Generating management updates

### Human Responsibilities

The human operator is responsible for:

* Reviewing recommendations
* Approving actions
* Executing operational changes
* Escalating incidents when necessary

This design ensures that the system remains safe, explainable, and aligned with enterprise operational practices.


## 10. Error Handling

Error handling is an important part of agentic systems because external tools, datasets, and AI services may fail or return incomplete information.

The CloudOps Incident Triage Agent includes multiple layers of error handling to improve reliability and user experience.

### Dataset Validation

Each tool validates the existence of its required dataset before processing requests.

Examples:

* Missing logs file
* Missing metrics file
* Missing service ownership data
* Missing runbook files

When a dataset cannot be found, the tool returns a structured error message instead of causing the application to fail.

### Historical Data Fallback

If no similar historical incidents are found, the agent continues processing using available evidence and reports that no historical matches exist.

### Service Lookup Fallback

If service ownership information cannot be located, the application returns a default response instead of stopping the workflow.

### AI Summary Fallback

The triage engine includes a fallback mechanism for AI-generated summaries.

If the Nebius AI service is unavailable or returns an error:

1. The exception is captured.
2. The application generates a rule-based summary.
3. The workflow continues normally.

This ensures that the application remains functional even if the AI service is unavailable.

### Human Review as a Safety Mechanism

The human approval checkpoint acts as an additional safeguard by requiring users to review recommendations before accepting them.

This prevents automated outputs from being treated as final operational decisions without human validation.

### Future Improvements

Future versions of the system could include:

* Automatic retries for AI requests
* Structured logging
* Confidence scoring
* Monitoring and alerting
* Persistent workflow state
* Advanced exception handling


## 11. Prompts Used During Vibe Coding

Throughout the project, AI-assisted development was used to accelerate implementation, architecture design, and troubleshooting.

Examples of prompts used during development include:

### Architecture Design

"Help me design a CloudOps Incident Triage Agent using Streamlit, LangGraph, and Nebius AI. The agent should collect evidence from logs, metrics, runbooks, historical incidents, and service ownership information."

### Dataset Creation

"Generate synthetic CloudOps incident data including alerts, metrics, logs, service ownership information, and historical incident records for a cloud operations environment."

### Tool Development

"Create Python tools that can search logs, retrieve metrics, retrieve runbooks, search historical incidents, and return service ownership information."

### Agent Workflow

"Design a triage workflow that gathers evidence from multiple tools and produces a unified incident analysis."

### Nebius AI Integration

"Create a Python module that uses Nebius AI through OpenAI-compatible APIs to generate executive incident summaries."

### Incident Communication

"Generate management-ready incident updates based on incident severity, root cause, and remediation actions."

### UI Development

"Design a professional Streamlit dashboard for CloudOps incident triage with metrics, incident findings, log evidence, historical incidents, and AI-generated summaries."

### Error Handling

"Implement fallback logic that allows the application to continue functioning when AI services or datasets are unavailable."


## 12. Iterations Tried

The project evolved through multiple iterations during development.

### Iteration 1: Basic Incident Dashboard

The initial version focused on displaying incident information within a Streamlit interface. The application was able to load incident data but did not provide meaningful analysis or recommendations.

### Iteration 2: Tool-Based Evidence Collection

The next iteration introduced specialized tools for:

* Log retrieval
* Metrics retrieval
* Runbook retrieval
* Historical incident retrieval
* Service ownership retrieval

This transformed the project from a simple dashboard into a tool-driven investigation workflow.

### Iteration 3: Centralized Triage Engine

A triage engine was introduced to orchestrate all tools and aggregate evidence into a unified incident record.

The engine became responsible for:

* Collecting evidence
* Identifying root causes
* Generating recommended actions
* Preparing context for AI analysis

### Iteration 4: Nebius AI Integration

Nebius AI was integrated using OpenAI-compatible APIs.

This allowed the system to generate:

* Executive summaries
* Incident updates
* Business-friendly explanations

This significantly improved the value of the application for non-technical stakeholders.

### Iteration 5: Human-in-the-Loop Workflow

A human approval checkpoint was added to ensure that recommendations could be reviewed before being accepted.

This aligned the project with enterprise operational practices and improved safety.

### Iteration 6: Enhanced User Experience

The user interface was enhanced with:

* Incident overview panels
* Metrics dashboards
* Historical incident views
* AI-generated findings
* Downloadable reports

These improvements made the application easier to demonstrate and use.


## 13. Learnings and Observations

Several important lessons were learned during the development of this project.

### Agentic Systems Require More Than AI Models

One of the biggest observations was that successful agentic systems depend heavily on workflow orchestration, tool integration, and data quality. The majority of the implementation effort focused on connecting tools, designing workflows, and managing data rather than simply calling an AI model.

### Structured Context Improves AI Performance

The quality of AI-generated summaries improved significantly when structured operational context was provided.

Combining:

* Metrics
* Historical incidents
* Runbooks
* Service ownership information

produced much more accurate and useful outputs than relying on the model alone.

### Human Oversight Remains Important

Although Nebius AI generated useful summaries and incident updates, human review remains necessary for validating findings and approving remediation actions.

This reinforced the importance of human-in-the-loop design patterns for operational systems.

### Synthetic Data Is Effective for Prototyping

Using synthetic incident data allowed rapid experimentation without requiring access to production systems or sensitive information.

This approach made it possible to focus on workflow design while maintaining security and privacy.

### AI Improves Communication

One of the most valuable outcomes was the ability to automatically generate executive summaries and incident updates. These outputs can significantly reduce communication overhead during operational incidents.


## 14. Limitations and Future Improvements

While the CloudOps Incident Triage Agent successfully demonstrates an agentic incident response workflow, several limitations remain.

### Current Limitations

* Uses synthetic datasets instead of live operational data
* Does not integrate with real monitoring systems
* Does not connect to enterprise ticketing platforms
* Does not perform automated remediation actions
* Uses a simplified orchestration model rather than a fully stateful LangGraph workflow

### Future Improvements

#### Monitoring Platform Integration

Future versions could integrate with:

* Azure Monitor
* AWS CloudWatch
* Datadog
* Splunk
* Elastic Observability

#### ITSM and Ticketing Integration

Potential enhancements include:

* Jira incident creation
* ServiceNow incident management
* Automated ticket updates
* Incident lifecycle tracking

#### Advanced Agent Workflows

Future agent capabilities may include:

* LangGraph state management
* Multi-agent collaboration
* Persistent memory
* Incident trend analysis
* Automated investigation workflows

#### Enhanced AI Capabilities

Potential AI enhancements include:

* Confidence scoring
* Root cause classification
* Automated remediation suggestions
* Incident timeline generation
* Knowledge base retrieval using RAG

#### Enterprise Readiness

Future enterprise features could include:

* Authentication and authorization
* Role-based access control
* Audit logging
* Incident analytics dashboards
* Multi-tenant support

These improvements would move the solution closer to a production-ready CloudOps incident management platform.


## 15. GitHub Link

GitHub Repository:

<ADD GITHUB REPOSITORY URL HERE>

Repository Contents:

* Streamlit application
* Triage engine
* Tool implementations
* Nebius AI integration
* Synthetic datasets
* Documentation
* Test scripts
* Example outputs

To run the application:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```
