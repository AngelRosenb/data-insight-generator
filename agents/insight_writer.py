class InsightAgent:
    """Agent: Insight Writer"""

    @staticmethod
    def generate(summary_stats):
        insights = []

        total = summary_stats.get("total_records", 0)
        avg_price = summary_stats.get("average_price", 0)
        max_price = summary_stats.get("max_price", 0)
        min_price = summary_stats.get("min_price", 0)

        insights.append(f"Total records analyzed: {total}")

        insights.append(
            f"Average price is ₹{avg_price:.2f}, "
            f"with values ranging from ₹{min_price:.2f} to ₹{max_price:.2f}."
        )

        if avg_price >= 50000:
            insights.append(
                "Pricing trends indicate a premium market segment with higher customer spending power."
            )
        else:
            insights.append(
                "Pricing trends indicate a budget to mid-range market focused on value-conscious customers."
            )

        if max_price > avg_price * 1.5:
            insights.append(
                "High-price outliers detected, suggesting flagship or luxury products."
            )

        insights.append(
            "Business Recommendation: Emphasize mid-range offerings for volume growth, "
            "while positioning premium products for higher margins."
        )

        return insights
