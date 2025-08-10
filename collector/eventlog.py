import subprocess
import json
from datetime import datetime, timedelta

def collect_security_events(hostname):
    try:
        query = "*[System[(EventID=4625) or (EventID=4624)]]"
        ps = (
            f"Get-WinEvent -FilterXPath '{query}' -LogName Security -MaxEvents 50 | "
            "Select-Object TimeCreated, Id, Message | ConvertTo-Json"
        )
        result = subprocess.run(
            ['powershell', '-Command', ps],
            capture_output=True, text=True, check=True
        )
        
        if not result.stdout.strip():
            return []
        events = json.loads(result.stdout)
        if isinstance(events, dict):
            events = [events]
        out = []
        for ev in events:
            out.append({
                "hostname": hostname,
                "timestamp": ev.get("TimeCreated"),
                "event_id": ev.get("Id"),
                "event_type": "failed_login" if ev.get("Id") == 4625 else "login",
                "message": ev.get("Message")
            })
        return out
    except Exception as e:
        return [{"hostname": hostname, "error": str(e)}]
