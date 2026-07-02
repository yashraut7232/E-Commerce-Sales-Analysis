import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("Sample - Superstore.csv", encoding="latin1")

profit = df.groupby("Category")["Profit"].sum()

print("Profit by Category:\n")
print(profit)

plt.figure(figsize=(8,5))
profit.plot(kind="bar", color="green")

plt.title("Profit by Category")
plt.xlabel("Category")
plt.ylabel("Total Profit")

plt.grid(axis="y", linestyle="--", alpha=0.7)
plt.tight_layout()
plt.savefig("charts/profit_by_category.png", dpi=300)
plt.show()