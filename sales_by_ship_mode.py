import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("Sample - Superstore.csv", encoding="latin1")

# Sales by Ship Mode
ship_mode_sales = (
    df.groupby("Ship Mode")["Sales"]
      .sum()
      .sort_values(ascending=False)
)

# Print results in terminal
print("Sales by Ship Mode:\n")
print(ship_mode_sales)

# Create bar chart
plt.figure(figsize=(8,5))

ship_mode_sales.plot(kind="bar", color="steelblue")

plt.title("Sales by Ship Mode")
plt.xlabel("Ship Mode")
plt.ylabel("Total Sales")

plt.xticks(rotation=20)
plt.grid(axis="y", linestyle="--", alpha=0.7)

plt.tight_layout()
plt.savefig("charts/sales_by_ship_mode.png", dpi=300)
plt.show()