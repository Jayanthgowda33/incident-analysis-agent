class TriageAgent:
    def run(self, alerts):
        services = list(set([a["service"] for a in alerts]))
        severity = "high" if any(a["severity"] == "high" for a in alerts) else "medium"
        start_time = alerts[0]["timestamp"]

        return {
            "services": services,
            "severity": severity,
            "start_time": start_time
        }