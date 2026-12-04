
import json
from datetime import datetime, timedelta, timezone
from pathlib import Path

OUTPUT_FILE = Path(__file__).with_name("sample_events.json")


def create_event(timestamp, ip, outcome, username):
    return {
        "@timestamp": timestamp.isoformat().replace("+00:00", "Z"),
        "event": {
            "category": ["authentication"],
            "outcome": outcome,
            "action": "user_login"
        },
        "source": {
            "ip": ip
        },
        "user": {
            "name": username
        },
        "message": f"Synthetic {outcome} login event from {ip}"
    }


def main():
    current_time = datetime.now(timezone.utc)
    events = []

    # Generate six failed login attempts
    for i in range(6):
        timestamp = current_time - timedelta(seconds=90 - i * 10)

        event = create_event(
            timestamp,
            "192.0.2.25",
            "failure",
            f"demo-user-{i + 1}"
        )

        events.append(event)

    # Generate two successful login attempts
    events.append(
        create_event(
            current_time - timedelta(seconds=35),
            "192.0.2.50",
            "success",
            "demo-user-a"
        )
    )

    events.append(
        create_event(
            current_time - timedelta(seconds=20),
            "192.0.2.60",
            "success",
            "demo-user-b"
        )
    )

    events.sort(key=lambda event: event["@timestamp"])

    OUTPUT_FILE.write_text(
        json.dumps(events, indent=2),
        encoding="utf-8"
    )

    print("Authentication events generated successfully!")
    print("Total events:", len(events))
    print("Output file:", OUTPUT_FILE)


if __name__ == "__main__":
    main()
