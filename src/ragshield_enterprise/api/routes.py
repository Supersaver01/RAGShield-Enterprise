from ragshield_enterprise.engine.orchestrator import Scanner
from ragshield_enterprise.reports.json_report import render_json

def health(): return {"status": "ok"}
def scan(payload): return render_json(Scanner().scan(payload))
