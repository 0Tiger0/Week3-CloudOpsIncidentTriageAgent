# Architecture Decision Record — Foundation

## Decision

Use a deterministic LangGraph pipeline with bounded LLM-assisted nodes rather than an unconstrained autonomous loop. This keeps the demonstration explainable, testable, and safe while still satisfying the agentic requirements of state, tools, branching, recovery, and human handoff.

## Planned graph

```mermaid
stateDiagram-v2
    [*] --> Intake
    Intake --> Clarification: required context missing
    Clarification --> Intake: human response
    Intake --> Triage: input valid
    Triage --> Evidence
    Evidence --> Diagnosis
    Diagnosis --> RiskGate
    RiskGate --> Approval: risky/write action
    RiskGate --> Report: read-only recommendation
    Approval --> Report: approved or rejected
    Report --> SaveMemory
    SaveMemory --> [*]
```

## Nodes and responsibilities

| Node | Responsibility | LLM required? |
|---|---|---:|
| Intake | Normalize alert and extract service, environment, symptoms, and missing fields | Yes, with structured output |
| Clarification | Pause and request missing information from the user | No |
| Triage | Classify category and severity | Yes, with deterministic validation |
| Evidence | Call log, metrics, runbook, and history tools; retry recoverable failures | No for retrieval; optional LLM query expansion |
| Diagnosis | Synthesize evidence into root cause, confidence, and recommendations | Yes |
| Risk gate | Detect risky/write actions and set approval requirements | Primarily deterministic |
| Approval | Pause graph with a JSON-serializable review payload | No |
| Report | Produce the final structured incident report | Yes |
| Save memory | Persist a compact incident summary locally | No |

## State design

`AgentState` is the contract shared by all nodes. Important design choices:

- The raw alert and normalized incident context are retained for traceability.
- Evidence, events, and errors are append-only collections.
- Tool attempts are explicit so retries can be bounded.
- Approval has a separate status from workflow status.
- Confidence is numeric and starts at zero.
- Final reports and persistent memory are written only after the review boundary.

## Session and persistent state

- **Graph/session state:** the current incident, gathered evidence, errors, recommendations, and approval decision.
- **Checkpoint identity:** a stable LangGraph `thread_id` for pausing and resuming one investigation.
- **Persistent domain memory:** a local JSON or SQLite store containing compact summaries of completed synthetic incidents.

## Human-in-the-loop boundary

Human review is required when the agent recommends a restart, rollback, scaling change, infrastructure modification, or finalizes a ticket/status update. The first implementation will use a LangGraph interrupt and resume with the same thread ID.

## Error-recovery policy

1. Validate tool input before a call.
2. Retry a recoverable tool failure once.
3. Broaden the query when a search returns no result.
4. Continue with partial evidence when safe.
5. Lower confidence and expose missing evidence.
6. Ask the human or stop when the missing information would make a recommendation unsafe.

## Security boundary

No real cloud API credentials or operational write tools are accepted. The `.env` file is ignored by Git, sample data is synthetic, and remediation remains advisory.
