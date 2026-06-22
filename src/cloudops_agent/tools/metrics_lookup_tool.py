import csv
from pathlib import Path


def get_metrics(incident_id: str) -> dict:
    """
    Lookup metrics for an incident.
    """

    metrics_file = Path("data/metrics.csv")

    if not metrics_file.exists():
        return {"error": "metrics.csv not found"}

    with open(metrics_file, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)

        for row in reader:
            if row["incident_id"] == incident_id:
                return row

    return {"error": f"No metrics found for {incident_id}"}