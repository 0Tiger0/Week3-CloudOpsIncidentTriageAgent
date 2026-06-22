import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1] / "src"))

from cloudops_agent.ai.incident_update_generator import (
    generate_incident_update,
)

update = generate_incident_update(
    service_name="payment-api",
    severity="HIGH",
    root_cause="Traffic spike combined with inefficient database queries",
    summary="""
Payment API is experiencing elevated CPU utilization
and increased latency. Historical incidents indicate
similar symptoms caused by traffic spikes and inefficient
database queries.
""",
)

print("\nINCIDENT UPDATE\n")
print(update)