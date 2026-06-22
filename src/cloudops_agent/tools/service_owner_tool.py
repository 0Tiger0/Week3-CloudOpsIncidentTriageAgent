import json
from pathlib import Path


def get_service_details(service_name: str) -> dict:
    """
    Return service ownership and support information.
    """

    services_file = Path("data/services.json")

    if not services_file.exists():
        return {"error": "services.json not found"}

    with open(services_file, "r", encoding="utf-8") as f:
        services = json.load(f)

    for service in services:
        if service["service"] == service_name:
            return service

    return {"error": f"Service not found: {service_name}"}