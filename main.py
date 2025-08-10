import os
import json
import platform
from collector.bitlocker import collect_bitlocker_info
from collector.eventlog import collect_security_events

def ensure_output():
    if not os.path.exists('output'):
        os.mkdir('output')

def main():
    hostname = os.environ.get('CROW_HOSTNAME', platform.node())
    
    bitlocker_data = collect_bitlocker_info(hostname)
    with open('output/bitlocker.json', 'w') as f:
        json.dump(bitlocker_data, f, indent=2)
    
    eventlog_data = collect_security_events(hostname)
    with open('output/eventlog.json', 'w') as f:
        json.dump(eventlog_data, f, indent=2)

if __name__ == "__main__":
    ensure_output()
    main()
