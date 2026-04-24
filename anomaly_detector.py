def detect_anomalies(metrics):
    anomalies = []
    for row in metrics:
        if row["latency"] > 500 or row["error_rate"] > 10:
            anomalies.append(row)
    return anomalies