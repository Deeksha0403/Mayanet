def analyze_event(event_type, description):

    event_type = event_type.upper()
    description = description.lower()

    if event_type == "RECONNAISSANCE":
        return {
            "threat_level": "LOW",
            "risk_score": 20,
            "analysis": "Possible information gathering activity"
        }

    elif event_type == "LOGIN_ATTEMPT":
        return {
            "threat_level": "MEDIUM",
            "risk_score": 50,
            "analysis": "Possible unauthorized login attempt"
        }

    elif event_type == "COMMAND_EXECUTION":
        return {
            "threat_level": "HIGH",
            "risk_score": 80,
            "analysis": "Suspicious command execution detected"
        }

    else:
        return {
            "threat_level": "UNKNOWN",
            "risk_score": 10,
            "analysis": "Unclassified activity"
        }