import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("Sample - Superstore.csv", encoding="latin1")

# Convert Order Date to datetime
df["Order Date"] = pd.to_datetime(df["Order Date"])

# Extract Year
df["Year"] = df["Order Date"].dt.year

# Calculate total profit by year
yearly_profit = (
    df.groupby("Year")["Profit"]
      .sum()
      .sort_index()
)

# Print results
print("Year-wise Profit:\n")
print(yearly_profit)

# Create line chart
plt.figure(figsize=(8,5))

plt.plot(
    yearly_profit.index,
    yearly_profit.values,
    marker="o",
    linewidth=2,
    color="green"
)

plt.title("Year-wise Profit Analysis")
plt.xlabel("Year")
plt.ylabel("Total Profit")

plt.grid(True, linestyle="--", alpha=0.7)

plt.tight_layout()
plt.savefig("charts/year_wise_profit.png", dpi=300)
plt.show()