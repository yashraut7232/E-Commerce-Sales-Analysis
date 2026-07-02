import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("Sample - Superstore.csv", encoding="latin1")

sales = df.groupby("Category")["Sales"].sum()

print(sales)

sales.plot(kind="bar")

plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Sales")

plt.tight_layout()
plt.savefig("charts/sales_by_category.png", dpi=300)
plt.show()