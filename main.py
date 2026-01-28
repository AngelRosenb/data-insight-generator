# main.py
from orchestrator import InsightOrchestrator

def main():
    print("🚀 Autonomous Data Insight Generator Started")

    csv_path = "data/sample_data.csv"  # your dataset path

    orchestrator = InsightOrchestrator(user_goal="Provide data-driven recommendations")
    summary_stats, insights, plan = orchestrator.run(csv_path)

    print("\n✅ Insight generation completed")
    print("\n📊 Summary Statistics:")
    print(summary_stats)
    print("\n📝 Insights:")
    for ins in insights:
        print(f"- {ins}")
    print("\n📌 Recommended Plan:")
    for step in plan:
        print(f"- {step}")

if __name__ == "__main__":
    main()
