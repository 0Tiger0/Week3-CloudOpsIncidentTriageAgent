import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1] / "src"))

from cloudops_agent.ai.summary_generator import generate_incident_summary

summary = generate_incident_summary(
    service_name="payment-api",
    alert_type="high_cpu",
    metrics={
        "cpu_percent": "92",
        "memory_percent": "68",
        "latency_ms": "1800",
        "error_rate_percent": "2.5",
    },
    root_cause="Traffic spike combined with inefficient database queries",
)

print("\nAI SUMMARY\n")
print(summary)