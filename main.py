import json
from datetime import datetime
from typing import List, Dict

def process_heartbeats(events: List[Dict[str, str]], expected_interval_seconds: int, allowed_misses: int) -> List[Dict[str, str]]:
    # Group valid events by service
    cleaned: Dict[str, List[datetime]] = {}
    for event in events:
        service = event.get('service')
        ts_str = event.get('timestamp')
        if service and ts_str:
            try:
                # Parse ISO timestamp (Z as UTC)
                dt = datetime.fromisoformat(ts_str.replace('Z', '+00:00'))
                if service not in cleaned:
                    cleaned[service] = []
                cleaned[service].append(dt)
            except ValueError:
                pass  # Skip invalid timestamps

    # Sort timestamps per service (remove duplicates if any)
    for serv in cleaned:
        cleaned[serv] = sorted(set(cleaned[serv]))

    # Detect alerts based on gaps
    alerts = []
    for serv, times in sorted(cleaned.items()):  # Sort services for consistent output order
        if len(times) < 2:
            continue
        for i in range(1, len(times)):
            prev = times[i-1]
            curr = times[i]
            gap_seconds = (curr - prev).total_seconds()
            if gap_seconds > allowed_misses * expected_interval_seconds:
                alert_at = curr.isoformat().replace('+00:00', 'Z')
                alerts.append({"service": serv, "alert_at": alert_at})

    return alerts

if __name__ == "__main__":
    with open('events-merito.json', 'r') as f:
        events = json.load(f)
    expected_interval_seconds = 60
    allowed_misses = 3
    result = process_heartbeats(events, expected_interval_seconds, allowed_misses)
    print(json.dumps(result, indent=4))
