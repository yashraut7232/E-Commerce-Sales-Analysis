import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("Sample - Superstore.csv", encoding="latin1")

# Select only numeric columns
numeric_df = df.select_dtypes(include=["number"])

# Display correlation matrix in terminal
correlation = numeric_df.corr()

print("Correlation Matrix:\n")
print(correlation)

# Create heatmap
plt.figure(figsize=(10, 8))

sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm",
    fmt=".2f",
    linewidths=0.5
)

plt.title("Correlation Heatmap")

plt.tight_layout()

plt.savefig("charts/correlation_heatmap.png", dpi=300)

plt.show()