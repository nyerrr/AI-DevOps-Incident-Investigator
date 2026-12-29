
from datetime import datetime

from app.services.incident_detector import group_errors


def test_group_related_errors():
    errors = [
        {
            "type": "database_down",
            "time": datetime(2026, 12, 29, 10, 0, 1),
            "message": "Database connection failed"
        },
        {
            "type": "database_down",
            "time": datetime(2026, 12, 29, 10, 0, 10),
            "message": "Database unavailable"
        },
        {
            "type": "database_down",
            "time": datetime(2026, 12, 29, 10, 0, 20),
            "message": "Database request failed"
        },
        {
            "type": "upstream_timeout",
            "time": datetime(2026, 12, 29, 10, 0, 25),
            "message": "Upstream server timed out"
        }
    ]

    incidents = group_errors(errors)

    print(f"Total incidents: {len(incidents)}")

    for incident in incidents:
        print(f"\nIncident type: {incident['type']}")
        print(f"Number of errors: {len(incident['errors'])}")
        print(f"First seen: {incident['first_seen']}")
        print(f"Last seen: {incident['last_seen']}")


if __name__ == "__main__":
    test_group_related_errors()
