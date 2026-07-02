import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("Sample - Superstore.csv", encoding="latin1")

# Convert Order Date to datetime
df["Order Date"] = pd.to_datetime(df["Order Date"])

# Group profit by month
monthly_profit = (
    df.groupby(df["Order Date"].dt.to_period("M"))["Profit"]
      .sum()
)

# Convert PeriodIndex to Timestamp for plotting
monthly_profit.index = monthly_profit.index.to_timestamp()

# Print results
print("Monthly Profit:\n")
print(monthly_profit)

# Plot line chart
plt.figure(figsize=(12,6))

plt.plot(
    monthly_profit.index,
    monthly_profit.values,
    marker="o",
    linewidth=2
)

plt.title("Profit Trend Over Time")
plt.xlabel("Month")
plt.ylabel("Total Profit")

plt.grid(True, linestyle="--", alpha=0.7)

plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig("charts/profit_trend_over_time.png", dpi=300)
plt.show()