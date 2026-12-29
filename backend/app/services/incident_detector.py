
from datetime import timedelta


def group_errors(errors):
    time_window = timedelta(minutes=1)

    incidents = []

    for error in errors:
        matched_incident = None

        for incident in incidents:
            if incident["type"] == error["type"]:
                time_difference = error["time"] - incident["last_seen"]

                if time_difference <= time_window:
                    matched_incident = incident
                    break

        if matched_incident:
            matched_incident["errors"].append(error)
            matched_incident["last_seen"] = error["time"]
        else:
            new_incident = {
                "type": error["type"],
                "first_seen": error["time"],
                "last_seen": error["time"],
                "errors": [error]
            }

            incidents.append(new_incident)

    return incidents
