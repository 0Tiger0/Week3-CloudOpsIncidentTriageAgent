from cloudops_agent.ai.summary_generator import generate_incident_summary
from cloudops_agent.tools.log_search_tool import search_logs
from cloudops_agent.tools.metrics_lookup_tool import get_metrics
from cloudops_agent.tools.runbook_lookup_tool import get_runbook
from cloudops_agent.tools.incident_history_tool import find_similar_incidents
from cloudops_agent.tools.service_owner_tool import get_service_details


def triage_incident(
    incident_id: str,
    service_name: str,
    alert_type: str
) -> dict:
    """
    Collect evidence from all tools and return
    a unified incident record.
    """

    logs = search_logs(service_name)
    metrics = get_metrics(incident_id)
    runbook = get_runbook(alert_type)
    history = find_similar_incidents(service_name)
    service_details = get_service_details(service_name)

    severity = service_details.get("criticality", "unknown")

    likely_root_cause = "Unknown"
    if history:
        likely_root_cause = history[0].get(
            "root_cause",
            "No historical root cause available."
        )

    if alert_type == "high_cpu":
        recommended_actions = [
            "Review recent deployments",
            "Check query performance",
            "Scale application instances",
        ]
    elif alert_type == "api_5xx":
        recommended_actions = [
            "Review deployment history",
            "Check service dependencies",
            "Consider rollback",
        ]
    elif alert_type == "db_latency":
        recommended_actions = [
            "Identify slow queries",
            "Review connection pool usage",
            "Scale database resources",
        ]
    elif alert_type == "memory_leak":
        recommended_actions = [
            "Review memory metrics",
            "Analyze object retention",
            "Restart affected service",
        ]
    else:
        recommended_actions = [
            "Collect more details",
            "Review recent logs",
            "Escalate to the owning team",
        ]

    try:
        summary = generate_incident_summary(
            service_name=service_name,
            alert_type=alert_type,
            metrics=metrics,
            root_cause=likely_root_cause,
        )
        summary_source = "Nebius AI"
    except Exception:
        summary = (
            f"{service_name} is experiencing {alert_type}. "
            f"Current metrics show CPU {metrics.get('cpu_percent', '0')}%, "
            f"memory {metrics.get('memory_percent', '0')}%, "
            f"latency {metrics.get('latency_ms', '0')} ms, "
            f"and error rate {metrics.get('error_rate_percent', '0')}%. "
            f"A similar historical incident suggests: {likely_root_cause}"
        )
        summary_source = "Fallback rule-based summary"

    return {
        "incident_id": incident_id,
        "service": service_name,
        "alert_type": alert_type,
        "severity": severity,
        "summary": summary,
        "summary_source": summary_source,
        "likely_root_cause": likely_root_cause,
        "recommended_actions": recommended_actions,
        "logs": logs,
        "metrics": metrics,
        "runbook": runbook,
        "history": history,
        "service_details": service_details,
    }