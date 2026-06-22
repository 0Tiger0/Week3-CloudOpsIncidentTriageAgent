from pathlib import Path


RUNBOOK_MAP = {
    "high_cpu": "high_cpu.md",
    "api_5xx": "api_5xx_spike.md",
    "db_latency": "db_latency.md",
    "memory_leak": "memory_leak.md",
}


def get_runbook(alert_type: str) -> str:
    """
    Returns the contents of the matching runbook.
    """

    filename = RUNBOOK_MAP.get(alert_type)

    if not filename:
        return "No matching runbook found."

    runbook_path = Path("data/runbooks") / filename

    if not runbook_path.exists():
        return f"Runbook file not found: {filename}"

    return runbook_path.read_text(encoding="utf-8")