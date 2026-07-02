import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("Sample - Superstore.csv", encoding="latin1")

# Sales by Segment
segment_sales = df.groupby("Segment")["Sales"].sum()

print("Sales by Segment:\n")
print(segment_sales)

plt.figure(figsize=(8,5))
segment_sales.plot(kind="bar", color="teal")

plt.title("Sales by Segment")
plt.xlabel("Segment")
plt.ylabel("Total Sales")

plt.grid(axis="y", linestyle="--", alpha=0.7)

plt.tight_layout()
plt.savefig("charts/sales_by_segment.png", dpi=300)
plt.show()