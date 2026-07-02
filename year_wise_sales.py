import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("Sample - Superstore.csv", encoding="latin1")

# Convert Order Date to datetime
df["Order Date"] = pd.to_datetime(df["Order Date"])

# Extract Year
df["Year"] = df["Order Date"].dt.year

# Calculate total sales by year
yearly_sales = (
    df.groupby("Year")["Sales"]
      .sum()
      .sort_index()
)

# Print results
print("Year-wise Sales:\n")
print(yearly_sales)

# Create line chart
plt.figure(figsize=(8,5))

plt.plot(
    yearly_sales.index,
    yearly_sales.values,
    marker="o",
    linewidth=2,
    color="blue"
)

plt.title("Year-wise Sales Analysis")
plt.xlabel("Year")
plt.ylabel("Total Sales")

plt.grid(True, linestyle="--", alpha=0.7)

plt.tight_layout()
plt.savefig("charts/year_wise_sales.png", dpi=300)
plt.show()