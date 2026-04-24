import json
from core.orchestrator import Orchestrator

def load_alerts():
    with open("data/alerts.json") as f:
        return json.load(f)

def main():
    alerts = load_alerts()
    orchestrator = Orchestrator()
    result = orchestrator.run(alerts)

    print("Final Output:")
    print(result)

    with open("outputs/incident_report.md", "w", encoding="utf-8") as f:
     f.write("# 🚨 Incident Report\n\n")

     f.write("## 🔹 Services Impacted\n")
     f.write(f"{result['triage']['services']}\n\n")

     f.write("## 🔹 Severity\n")
     f.write(f"{result['triage']['severity']}\n\n")

     f.write("## 🔹 Timeline\n")
     for t in result["timeline"]:
        f.write(f"- {t}\n")

     f.write("\n## 🔹 Hypotheses\n")
     for h in result["hypotheses"]:
        f.write(f"- {h}\n")
    
    print("DEBUG EVIDENCE:", result)

        # 🔍 Load gold (expected output)
    with open("gold/expected.json") as f:
        gold = json.load(f)

    # Handle hypothesis format (string or dict)
    if isinstance(result["hypotheses"][0], dict):
        predicted = result["hypotheses"][0]["hypothesis"]
    else:
        predicted = result["hypotheses"][0]

    print("\nEvaluation:")
    print("Expected Root Cause:", gold["root_cause"])
    print("Predicted Root Cause:", predicted)

    print("\nExpected Services:", gold["services"])
    print("Predicted Services:", result["triage"]["services"])

if __name__ == "__main__":
    main()