import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1] / "src"))

from cloudops_agent.tools.runbook_lookup_tool import get_runbook

print(get_runbook("high_cpu"))