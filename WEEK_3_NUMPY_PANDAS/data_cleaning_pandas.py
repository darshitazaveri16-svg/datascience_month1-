
import pandas as pd

# Dataset with missing values and duplicates
data = {
    "Name": ["Amit", "Riya", "Karan", "Amit", "Neha", "Raj"],
    "Age": [21, 22, 20, 21, None, 23],
    "Marks": [85, 90, None, 85, 88, 60]
}

df = pd.DataFrame(data)

print("Original Dataset:")
print(df)

# 1. Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# 2. Remove duplicate records
df = df.drop_duplicates()

# 3. Fill missing Age with average age
df["Age"] = df["Age"].fillna(df["Age"].mean())

# 4. Fill missing Marks with average marks
df["Marks"] = df["Marks"].fillna(df["Marks"].mean())

# 5. Remove records with marks below 70
df = df[df["Marks"] >= 70]

print("\nCleaned Dataset:")
print(df)

# 6. Reset index
df = df.reset_index(drop=True)

print("\nFinal Dataset:")
print(df)
