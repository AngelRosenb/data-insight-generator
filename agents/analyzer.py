# agents/analyzer.py
class DataAnalyzerAgent:
    """Agent: Provides summary statistics"""

    def analyze(self, df):
        numeric_cols = df.select_dtypes(include=['float64', 'int64'])
        summary = {
            "total_records": len(df),
        }
        if not numeric_cols.empty:
            summary["average_price"] = numeric_cols.mean().iloc[0]
            summary["max_price"] = numeric_cols.max().iloc[0]
            summary["min_price"] = numeric_cols.min().iloc[0]
        return summary
