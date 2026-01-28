# agents/planner.py
class PlannerAgent:
    """Agent: Generates simple action plan from insights"""

    def __init__(self, user_goal):
        self.user_goal = user_goal

    def plan(self, insights):
        plan = [
            f"Goal: {self.user_goal}",
            "Review insights carefully",
            "Prioritize key recommendations",
            "Assign tasks based on insights",
            "Monitor implementation and results"
        ]
        return plan
