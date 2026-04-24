class HypothesisAgent:
    def run(self, evidence):
        hypotheses = []

        for log in evidence["log_evidence"]:
            text = log.lower()

            if "timeout" in text:
                hypotheses.append("payments service timeout")

            if "not responding" in text:
                hypotheses.append("dependency service failure")

            if "retry failed" in text:
                hypotheses.append("retry mechanism failure")

        for metric in evidence["metric_evidence"]:
            if "error_rate" in metric:
                hypotheses.append("high error rate in service")

        return list(set(hypotheses)) if hypotheses else ["inconclusive"]