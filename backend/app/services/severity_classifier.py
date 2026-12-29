def classify_error(message):
    message = message.lower()

    #RULE 1: Database Failure
    if "database" in message and (
        "failed" in message or "down" in message
    ):
        return {
            "type": "database_down",
            "severity": "CRITICAL"
        }

    #RULE 2: Out of Memory
    elif "out of memory" in message or "memory exhausted" in message:
        return {
            "type": "out_of_memory",
            "severity": "CRITICAL"
        }
    #RULE 3: Upstream Timeout
    elif "timeout" in message or "timed out" in message:
        return {
            "type": "upstream_timeout",
            "severity": "HIGH"
        }

    #RULE 4: Authentication Failure
    elif "invalid credentials" in message or "wrong password" in message:
        return {
            "type": "wrong_credentials",
            "severity": "MEDIUM"
        }

    #RULE 5: Unknown Error
    else:
        return {
            "type": "unknown_error",
            "severity": "LOW"
        }