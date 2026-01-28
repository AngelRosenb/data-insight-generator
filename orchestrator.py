# orchestrator.py
import pandas as pd
from agents.data_cleaner import DataCleanerAgent
from agents.analyzer import DataAnalyzerAgent
from agents.visualizer import VisualizationAgent
from agents.insight_writer import InsightAgent
from agents.planner import PlannerAgent  # requires user_goal

class InsightOrchestrator:
    def __init__(self, user_goal="Generate actionable business insights"):
        # Initialize all agents
        self.cleaner = DataCleanerAgent()
        self.analyzer = DataAnalyzerAgent()
        self.visualizer = VisualizationAgent()
        self.insight = InsightAgent()
        self.planner = PlannerAgent(user_goal)

    def run(self, file_path):
        # Step 1: Load data
        print("📥 Loading data...")
        df = pd.read_csv(file_path)

        # Step 2: Clean data
        print("🧹 Cleaning data...")
        df = self.cleaner.clean(df)

        # Step 3: Analyze data
        print("📊 Analyzing data...")
        summary_stats = self.analyzer.analyze(df)

        # Step 4: Visualize data
        print("📈 Generating visualizations...")
        self.visualizer.plot(df)

        # Step 5: Generate insights
        print("🧠 Generating insights...")
        insights = self.insight.generate(summary_stats)

        # Step 6: Generate plan
        print("📝 Generating plan...")
        plan = self.planner.plan(insights)

        return summary_stats, insights, plan
