from tools.log_search import search_logs
from tools.metrics_parser import parse_metrics
from tools.anomaly_detector import detect_anomalies

class ForensicsAgent:
    def run(self):
        # 🔍 Search logs
        log_results = search_logs("data/logs/orders.log", "ERROR")

        log_evidence = [
            f"logs/orders.log:L{line_no} -> {line}"
            for line_no, line in log_results
        ]

        # 📊 Parse metrics
        metrics = parse_metrics("data/metrics.csv")
        anomalies = detect_anomalies(metrics)

        metric_evidence = [
            f"metrics.csv:{row['timestamp']} latency={row['latency']} error_rate={row['error_rate']}"
            for row in anomalies
        ]

        return {
            "log_evidence": log_evidence,
            "metric_evidence": metric_evidence
        }