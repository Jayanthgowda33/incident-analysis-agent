def build_timeline(evidence):
    timeline = []

    # Handle log evidence (strings)
    for e in evidence.get("log_evidence", []):
        timeline.append(f"LOG: {e}")

    # Handle metric evidence (strings)
    for m in evidence.get("metric_evidence", []):
        timeline.append(f"METRIC: {m}")

    return timeline