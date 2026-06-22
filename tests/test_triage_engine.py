import sys
from pathlib import Path
from pprint import pprint

sys.path.append(str(Path(__file__).resolve().parents[1] / "src"))

from cloudops_agent.engines.triage_engine import triage_incident

result = triage_incident(
    incident_id="INC-001",
    service_name="payment-api",
    alert_type="high_cpu"
)

pprint(result)