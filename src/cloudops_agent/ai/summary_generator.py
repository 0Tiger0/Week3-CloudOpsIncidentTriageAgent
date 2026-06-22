import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()


client = OpenAI(
    api_key=os.getenv("NEBIUS_API_KEY"),
    base_url=os.getenv("NEBIUS_BASE_URL"),
)


def generate_incident_summary(
    service_name: str,
    alert_type: str,
    metrics: dict,
    root_cause: str,
) -> str:
    """
    Generate an AI-powered executive summary.
    """

    model = os.getenv(
        "NEBIUS_MODEL",
        "meta-llama/Meta-Llama-3.1-70B-Instruct",
    )

    prompt = f"""
You are a senior Cloud Operations engineer.

Create a concise executive summary for this incident.

Service: {service_name}
Alert Type: {alert_type}
CPU: {metrics.get('cpu_percent')}
Memory: {metrics.get('memory_percent')}
Latency: {metrics.get('latency_ms')}
Error Rate: {metrics.get('error_rate_percent')}
Likely Root Cause: {root_cause}

Write 3-5 professional sentences.
"""

    response = client.chat.completions.create(
        model=model,
        messages=[
            {
                "role": "system",
                "content": "You are an expert CloudOps incident analyst.",
            },
            {
                "role": "user",
                "content": prompt,
            },
        ],
        temperature=0.3,
    )

    return response.choices[0].message.content