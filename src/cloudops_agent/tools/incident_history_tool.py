import json
from pathlib import Path


def find_similar_incidents(service_name: str) -> list:
    """
    Return historical incidents for a given service.
    """

    history_file = Path("data/incident_history.json")

    if not history_file.exists():
        return [{"error": "incident_history.json not found"}]

    with open(history_file, "r", encoding="utf-8") as f:
        history = json.load(f)

    matches = []

    for incident in history:
        if incident["service"] == service_name:
            matches.append(incident)

    return matches