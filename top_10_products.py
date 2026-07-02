import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("Sample - Superstore.csv", encoding="latin1")

# Top 10 products by sales
top_products = (
    df.groupby("Product Name")["Sales"]
      .sum()
      .sort_values(ascending=False)
      .head(10)
)

# Print results
print("Top 10 Products by Sales:\n")
print(top_products)

# Create bar chart
plt.figure(figsize=(14,6))

top_products.plot(kind="bar", color="royalblue")

plt.title("Top 10 Products by Sales")
plt.xlabel("Product Name")
plt.ylabel("Total Sales")

plt.xticks(rotation=45, ha="right")
plt.grid(axis="y", linestyle="--", alpha=0.7)

plt.tight_layout()
plt.savefig("charts/top_10_products.png", dpi=300)
plt.show()