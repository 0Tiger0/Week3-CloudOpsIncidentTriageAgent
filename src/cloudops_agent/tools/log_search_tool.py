import json
from pathlib import Path


def search_logs(service_name: str) -> list:
    """
    Search logs.jsonl for a given service name.
    Returns matching log entries.
    """

    logs_file = Path("data/logs.jsonl")

    if not logs_file.exists():
        return [{"error": "logs.jsonl not found"}]

    results = []

    with open(logs_file, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()

            if not line:
                continue

            try:
                log_entry = json.loads(line)

                if log_entry.get("service") == service_name:
                    results.append(log_entry)

            except json.JSONDecodeError:
                continue

    return results