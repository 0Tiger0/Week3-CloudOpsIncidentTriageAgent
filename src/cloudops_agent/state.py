"""Typed state contract for the CloudOps incident-triage graph.

The state is deliberately explicit. Every graph node will read a subset of
these fields and return only the fields it changes. Append-only event and error
lists use LangGraph reducers so evidence from earlier nodes is not overwritten.
"""

from __future__ import annotations

from datetime import UTC, datetime
from operator import add
from typing import Annotated, Any, Literal, TypedDict
from uuid import uuid4

Severity = Literal["unknown", "low", "medium", "high", "critical"]
IncidentCategory = Literal[
    "unknown",
    "availability",
    "performance",
    "capacity",
    "deployment",
    "database",
    "network",
    "security",
]
WorkflowStatus = Literal[
    "new",
    "intake",
    "needs_clarification",
    "triage",
    "collecting_evidence",
    "diagnosing",
    "awaiting_approval",
    "reporting",
    "complete",
    "failed",
]
ApprovalStatus = Literal["not_required", "pending", "approved", "rejected"]
EvidenceSource = Literal["logs", "metrics", "runbook", "incident_history"]
ToolName = Literal[
    "log_search",
    "metrics_lookup",
    "runbook_lookup",
    "incident_history",
    "ticket_draft",
]


class IncidentContext(TypedDict):
    """Normalized incident information extracted from the user's alert."""

    incident_id: str
    raw_alert: str
    service: str | None
    environment: str | None
    observed_at: str
    symptoms: list[str]
    missing_fields: list[str]


class EvidenceItem(TypedDict):
    """One fact collected from a read-only tool."""

    source: EvidenceSource
    summary: str
    details: dict[str, Any]
    confidence: float


class ToolError(TypedDict):
    """A recoverable or terminal tool failure recorded for transparency."""

    tool: ToolName
    attempt: int
    message: str
    recoverable: bool
    occurred_at: str


class AgentEvent(TypedDict):
    """An append-only workflow event for the UI and final documentation."""

    node: str
    message: str
    occurred_at: str


class AgentState(TypedDict):
    """Complete shared state passed through the LangGraph workflow."""

    incident: IncidentContext
    workflow_status: WorkflowStatus
    category: IncidentCategory
    severity: Severity
    evidence: Annotated[list[EvidenceItem], add]
    tool_attempts: dict[str, int]
    likely_root_cause: str | None
    recommended_actions: list[str]
    risky_actions: list[str]
    requires_human_approval: bool
    approval_status: ApprovalStatus
    approval_feedback: str | None
    confidence: float
    ticket_draft: str | None
    final_report: str | None
    memory_saved: bool
    events: Annotated[list[AgentEvent], add]
    errors: Annotated[list[ToolError], add]


def utc_now() -> str:
    """Return an ISO-8601 UTC timestamp suitable for JSON persistence."""

    return datetime.now(UTC).isoformat()


def build_initial_state(
    raw_alert: str,
    *,
    incident_id: str | None = None,
    observed_at: str | None = None,
) -> AgentState:
    """Create a validated initial state for a new incident investigation.

    Args:
        raw_alert: Human-readable alert or incident description.
        incident_id: Optional externally supplied ID. A local ID is generated when omitted.
        observed_at: Optional ISO-8601 timestamp. Current UTC time is used when omitted.

    Raises:
        ValueError: If the alert is empty after whitespace normalization.
    """

    normalized_alert = " ".join(raw_alert.split())
    if not normalized_alert:
        raise ValueError("raw_alert must contain a non-whitespace incident description")

    normalized_id = incident_id.strip() if incident_id else f"INC-{uuid4().hex[:8].upper()}"
    if not normalized_id:
        raise ValueError("incident_id cannot be blank")

    timestamp = observed_at or utc_now()

    return AgentState(
        incident=IncidentContext(
            incident_id=normalized_id,
            raw_alert=normalized_alert,
            service=None,
            environment=None,
            observed_at=timestamp,
            symptoms=[],
            missing_fields=[],
        ),
        workflow_status="new",
        category="unknown",
        severity="unknown",
        evidence=[],
        tool_attempts={},
        likely_root_cause=None,
        recommended_actions=[],
        risky_actions=[],
        requires_human_approval=False,
        approval_status="not_required",
        approval_feedback=None,
        confidence=0.0,
        ticket_draft=None,
        final_report=None,
        memory_saved=False,
        events=[
            AgentEvent(
                node="system",
                message="Incident state initialized.",
                occurred_at=timestamp,
            )
        ],
        errors=[],
    )
