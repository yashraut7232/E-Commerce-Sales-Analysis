import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("Sample - Superstore.csv", encoding="latin1")

top_profit_states = (
    df.groupby("State")["Profit"]
      .sum()
      .sort_values(ascending=False)
      .head(10)
)

print("Top 10 States by Profit:\n")
print(top_profit_states)

plt.figure(figsize=(10,6))
top_profit_states.plot(kind="bar", color="green")

plt.title("Top 10 States by Profit")
plt.xlabel("State")
plt.ylabel("Profit")

plt.xticks(rotation=45)

plt.grid(axis="y", linestyle="--", alpha=0.7)

plt.tight_layout()
plt.savefig("charts/profit_by_state.png", dpi=300)
plt.show()