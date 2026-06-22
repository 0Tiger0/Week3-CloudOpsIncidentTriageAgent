import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1] / "src"))

from cloudops_agent.tools.log_search_tool import search_logs

results = search_logs("payment-api")

print("\nResults:")
for item in results:
    print(item)