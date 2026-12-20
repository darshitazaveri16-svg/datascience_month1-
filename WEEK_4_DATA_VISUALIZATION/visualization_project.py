
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Student Dataset
data = {
    "Name": ["Amit", "Riya", "Karan", "Neha", "Raj", "Priya"],
    "Maths": [85, 90, 75, 88, 60, 95],
    "Science": [80, 95, 70, 85, 65, 92],
    "English": [78, 88, 72, 90, 62, 94]
}

df = pd.DataFrame(data)

# Calculate Average Marks
df["Average"] = df[["Maths", "Science", "English"]].mean(axis=1)

print("Student Performance:")
print(df)

# 1. Bar Chart - Average Marks
plt.figure(figsize=(9, 5))
plt.bar(df["Name"], df["Average"])
plt.title("Student Average Marks")
plt.xlabel("Students")
plt.ylabel("Average Marks")
plt.show()

# 2. Line Chart - Subject Marks
plt.figure(figsize=(9, 5))
plt.plot(df["Name"], df["Maths"], marker="o", label="Maths")
plt.plot(df["Name"], df["Science"], marker="o", label="Science")
plt.plot(df["Name"], df["English"], marker="o", label="English")
plt.title("Subject-wise Performance")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.legend()
plt.show()

# 3. Histogram - Average Distribution
plt.figure(figsize=(8, 5))
plt.hist(df["Average"], bins=5, edgecolor="black")
plt.title("Distribution of Average Marks")
plt.xlabel("Average Marks")
plt.ylabel("Frequency")
plt.show()

# 4. Heatmap - Subject Correlation
plt.figure(figsize=(7, 5))
correlation = df[["Maths", "Science", "English"]].corr()
sns.heatmap(correlation, annot=True, cmap="coolwarm")
plt.title("Subject Correlation")
plt.show()
