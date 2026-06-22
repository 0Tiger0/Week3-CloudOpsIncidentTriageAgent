import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("NEBIUS_API_KEY"),
    base_url=os.getenv("NEBIUS_BASE_URL"),
)


def generate_incident_update(
    service_name: str,
    severity: str,
    root_cause: str,
    summary: str,
) -> str:
    """
    Generate a management-friendly incident update.
    """

    model = os.getenv(
        "NEBIUS_MODEL",
        "meta-llama/Llama-3.3-70B-Instruct",
    )

    prompt = f"""
You are a Cloud Operations Manager.

Create a concise executive incident update.

Service: {service_name}
Severity: {severity}
Likely Root Cause: {root_cause}

Summary:
{summary}

Write:
- Current status
- Business impact
- Actions being taken

Keep it professional and concise.
"""

    response = client.chat.completions.create(
        model=model,
        messages=[
            {
                "role": "system",
                "content": "You write executive incident communications.",
            },
            {
                "role": "user",
                "content": prompt,
            },
        ],
        temperature=0.2,
    )

    return response.choices[0].message.content