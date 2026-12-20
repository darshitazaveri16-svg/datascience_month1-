
import pandas as pd

# 1. Create a Series
marks = pd.Series([85, 90, 75, 88, 92])
print("Pandas Series:")
print(marks)

# 2. Create a DataFrame
data = {
    "Name": ["Amit", "Riya", "Karan", "Neha", "Raj"],
    "Age": [21, 22, 20, 23, 21],
    "Marks": [85, 90, 75, 88, 92]
}

df = pd.DataFrame(data)

print("\nDataFrame:")
print(df)

# 3. Display first rows
print("\nFirst Two Rows:")
print(df.head(2))

# 4. Display information
print("\nData Information:")
df.info()

# 5. Statistical summary
print("\nStatistical Summary:")
print(df.describe())

# 6. Select a column
print("\nStudent Names:")
print(df["Name"])

# 7. Select rows
print("\nFirst Row:")
print(df.iloc[0])

# 8. Filter students
print("\nStudents with Marks Above 80:")
print(df[df["Marks"] > 80])
