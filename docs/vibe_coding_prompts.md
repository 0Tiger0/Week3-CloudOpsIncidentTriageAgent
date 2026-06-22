# Vibe-Coding Prompt Log

Keep every meaningful prompt, result, correction, and decision here. This file will be summarized in the final Google Doc.

## Prompt 001 — Foundation and state contract

**Date:** 2026-06-19  
**Goal:** Create the first build increment without adding model calls prematurely.

```text
Create a production-minded starter repository for a Streamlit and LangGraph project named
CloudOps Incident Triage Agent. Start only with the repository skeleton, typed shared state,
environment configuration, a minimal incident-intake UI, architecture documentation, and tests.
The agent will later classify simulated cloud incidents, call local log/metrics/runbook/history
tools, pause for human approval before risky recommendations, and produce a final report.
Do not connect to real cloud accounts or make an LLM call in this first increment. Use explicit
state fields for evidence, tool failures, retries, confidence, approval, final report, and memory.
```

### Output accepted

- `AgentState` typed contract
- safe default-state constructor
- configuration class with Nebius placeholders
- Streamlit state-initialization shell
- test scaffold
- architecture and scope documents

### Review observations

- State was defined before graph nodes to prevent incompatible node contracts later.
- Human approval and error records are first-class state rather than UI-only behavior.
- The API key is not required until the model integration milestone.

## Prompt template for future iterations

```text
Context:
Current behavior:
Expected behavior:
Constraints and safety boundary:
Files that may change:
Tests that must pass:
Return a concise explanation of the design decision and the patch.
```
