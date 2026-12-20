
import seaborn as sns
import matplotlib.pyplot as plt

# Load Sample Dataset
df = sns.load_dataset("tips")

print(df.head())

# 1. Scatter Plot
sns.scatterplot(data=df, x="total_bill", y="tip")
plt.title("Total Bill vs Tip")
plt.show()

# 2. Histogram
sns.histplot(data=df, x="total_bill", bins=20)
plt.title("Total Bill Distribution")
plt.show()

# 3. Box Plot
sns.boxplot(data=df, x="day", y="total_bill")
plt.title("Total Bill by Day")
plt.show()

# 4. Heatmap
numeric_df = df.select_dtypes(include="number")
correlation = numeric_df.corr()

sns.heatmap(correlation, annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.show()

# 5. Bar Plot
sns.barplot(data=df, x="day", y="total_bill")
plt.title("Average Bill by Day")
plt.show()
