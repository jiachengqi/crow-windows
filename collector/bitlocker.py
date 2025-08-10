import subprocess
import re

def collect_bitlocker_info(hostname):
    try:
        result = subprocess.run(
            ['powershell', '-Command', 'manage-bde -status'],
            capture_output=True, text=True, check=True
        )
        drives = []
        current = {}
        for line in result.stdout.splitlines():
            if line.strip().startswith("Volume"):
                if current:
                    drives.append(current)
                    current = {}
                current["hostname"] = hostname
                m = re.match(r"Volume\s+([A-Z]:)", line.strip())
                if m:
                    current["volume"] = m.group(1)
                else:
                    current["volume"] = ""
            elif "Conversion Status:" in line:
                status = line.split(":",1)[-1].strip()
                current["status"] = status
                current["encrypted"] = "Fully Encrypted" in status
            elif "Encryption Method:" in line:
                method = line.split(":",1)[-1].strip()
                current["encryption_method"] = method if method else "None"
        if current:
            drives.append(current)
        return drives
    except Exception as e:
        return [{"hostname": hostname, "error": str(e)}]
