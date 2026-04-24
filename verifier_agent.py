class VerifierAgent:
    def run(self, hypotheses, evidence):
        verified = []

        for h in hypotheses:
            if "timeout" in h.lower():
                verified.append(h)

        if not verified:
            return ["inconclusive"]

        return verified