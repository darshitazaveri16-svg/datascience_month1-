
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

data = {
    "Product": ["Laptop", "Mobile", "Tablet", "Headphones", "Keyboard"],
    "Sales": [120, 200, 90, 150, 110],
    "Profit": [30, 50, 20, 40, 25]
}

df = pd.DataFrame(data)

print("Product Dataset:")
print(df)

# Sales Comparison
plt.figure(figsize=(8, 5))
sns.barplot(data=df, x="Product", y="Sales")
plt.title("Product Sales Comparison")
plt.xticks(rotation=20)
plt.tight_layout()
plt.show()

# Sales vs Profit
plt.figure(figsize=(8, 5))
sns.scatterplot(data=df, x="Sales", y="Profit", hue="Product", s=100)
plt.title("Sales vs Profit")
plt.tight_layout()
plt.show()

# Sales Distribution
plt.figure(figsize=(8, 5))
sns.histplot(data=df, x="Sales", bins=5)
plt.title("Sales Distribution")
plt.show()

# Summary
print("\nTotal Sales:", df["Sales"].sum())
print("Average Sales:", df["Sales"].mean())
print("Highest Sales:", df["Sales"].max())
print("Highest Selling Product:")
print(df.loc[df["Sales"].idxmax(), "Product"])
