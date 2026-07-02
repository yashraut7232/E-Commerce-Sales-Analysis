import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("Sample - Superstore.csv", encoding="latin1")

region_sales = df.groupby("Region")["Sales"].sum()

print(region_sales)

plt.figure(figsize=(7,7))
plt.pie(region_sales, labels=region_sales.index, autopct="%1.1f%%", startangle=90)

plt.title("Sales by Region")

plt.tight_layout()
plt.savefig("charts/sales_by_region.png", dpi=300)
plt.show()