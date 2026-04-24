from tools.timeline_builder import build_timeline

class Orchestrator:
    def __init__(self):
        from agents.triage_agent import TriageAgent
        from agents.forensics_agent import ForensicsAgent
        from agents.hypothesis_agent import HypothesisAgent
        from agents.verifier_agent import VerifierAgent

        self.triage = TriageAgent()
        self.forensics = ForensicsAgent()
        self.hypothesis = HypothesisAgent()
        self.verifier = VerifierAgent()

    def run(self, alerts):
        triage_data = self.triage.run(alerts)

        evidence = self.forensics.run()
        print("DEBUG REAL EVIDENCE:", evidence)  # 👈 ADD THIS

        hypotheses = self.hypothesis.run(evidence)
        verified = self.verifier.run(hypotheses, evidence)

        timeline = build_timeline(evidence)

        return {
            "triage": triage_data,
            "hypotheses": verified,
            "timeline": timeline,
            "evidence": evidence   # 👈 ADD THIS
        }