import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("Sample - Superstore.csv", encoding="latin1")

# Print first few rows
print(df[["Discount", "Profit"]].head())

# Scatter plot
plt.figure(figsize=(10,6))

plt.scatter(df["Discount"], df["Profit"], alpha=0.5)

plt.title("Discount vs Profit")
plt.xlabel("Discount")
plt.ylabel("Profit")

plt.grid(True)

plt.tight_layout()
plt.savefig("charts/discount_vs_profit.png", dpi=300)
plt.show()