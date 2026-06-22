# Project Scope

## Project title

**CloudOps Incident Triage Agent**

## Project overview

The project is a Streamlit-based agentic AI application that helps a cloud engineer investigate simulated production incidents. It will classify an alert, gather evidence from synthetic data sources, propose a likely root cause and next steps, pause for human review when an action is risky, and produce a structured incident report.

## Target user

Cloud engineers, DevOps engineers, site reliability engineers, and IT operations analysts.

## In scope

- Simulated incident intake and validation
- Incident type and severity classification
- Synthetic log search
- Mock metrics lookup
- Local runbook retrieval
- Similar-incident lookup and persistent incident memory
- Evidence-grounded diagnosis and confidence score
- Human approval before risky recommendations or ticket finalization
- Structured Markdown or JSON triage report
- Tool retry and graceful fallback behavior
- At least three evaluated incident scenarios
- Nebius Token Factory for at least one model call

## Out of scope

- Real AWS, Azure, or Google Cloud credentials
- Real production logs or customer data
- Automatic service restarts, rollbacks, scaling, deletion, or deployment
- Automatic Jira, ServiceNow, Slack, or email publishing
- Autonomous changes to infrastructure
- Production-grade authentication, authorization, or multi-tenancy

## Definition of done

The agent successfully triages at least three simulated incidents in under five minutes each, uses multiple tools, preserves state between workflow steps, handles at least one tool failure, pauses for human approval where required, and generates a readable final report.

## Required assignment deliverables

1. Project documentation in Google Docs, including overview, datasets, vibe-coding prompts, iterations, and learnings.
2. A live video demonstration of five minutes or less.
3. A GitHub repository containing the code and project assets.
