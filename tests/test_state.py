"""Tests for the milestone-1 agent-state contract."""

from __future__ import annotations

import re

import pytest

from cloudops_agent.state import build_initial_state


def test_build_initial_state_sets_safe_defaults() -> None:
    state = build_initial_state(
        "High CPU on payment-api in production",
        incident_id="INC-001",
        observed_at="2026-06-19T12:00:00+00:00",
    )

    assert state["incident"]["incident_id"] == "INC-001"
    assert state["incident"]["raw_alert"] == "High CPU on payment-api in production"
    assert state["workflow_status"] == "new"
    assert state["severity"] == "unknown"
    assert state["category"] == "unknown"
    assert state["requires_human_approval"] is False
    assert state["approval_status"] == "not_required"
    assert state["evidence"] == []
    assert state["errors"] == []
    assert state["memory_saved"] is False


def test_build_initial_state_normalizes_whitespace() -> None:
    state = build_initial_state("  High CPU\n\non   payment-api  ")
    assert state["incident"]["raw_alert"] == "High CPU on payment-api"


def test_build_initial_state_generates_incident_id() -> None:
    state = build_initial_state("API error-rate alert")
    assert re.fullmatch(r"INC-[A-F0-9]{8}", state["incident"]["incident_id"])


@pytest.mark.parametrize("alert", ["", " ", "\n\t"])
def test_build_initial_state_rejects_empty_alert(alert: str) -> None:
    with pytest.raises(ValueError, match="raw_alert"):
        build_initial_state(alert)


def test_build_initial_state_rejects_blank_explicit_incident_id() -> None:
    with pytest.raises(ValueError, match="incident_id"):
        build_initial_state("Database latency alert", incident_id="   ")
