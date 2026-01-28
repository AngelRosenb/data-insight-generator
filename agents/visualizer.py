# agents/visualizer.py
import matplotlib.pyplot as plt

class VisualizationAgent:
    """Agent: Generates visualizations"""

    def plot(self, df):
        numeric_cols = df.select_dtypes(include=['float64', 'int64']).columns
        for col in numeric_cols:
            plt.figure(figsize=(6,4))
            df[col].hist(bins=20)
            plt.title(f"Distribution of {col}")
            plt.xlabel(col)
            plt.ylabel("Frequency")
            plt.show()
