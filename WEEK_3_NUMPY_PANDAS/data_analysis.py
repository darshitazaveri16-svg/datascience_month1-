
import pandas as pd

# Student Dataset
data = {
    "Name": ["Amit", "Riya", "Karan", "Neha", "Raj", "Priya"],
    "Subject": ["Python", "Python", "Python", "Python", "Python", "Python"],
    "Marks": [85, 90, 75, 88, 60, 95],
    "Attendance": [90, 95, 80, 85, 70, 98]
}

df = pd.DataFrame(data)

print("Original Dataset:")
print(df)

# 1. Average Marks
print("\nAverage Marks:", df["Marks"].mean())

# 2. Highest Marks
print("Highest Marks:", df["Marks"].max())

# 3. Lowest Marks
print("Lowest Marks:", df["Marks"].min())

# 4. Student with Highest Marks
top_student = df.loc[df["Marks"].idxmax()]
print("\nTop Student:")
print(top_student)

# 5. Students Scoring Above 80
high_scorers = df[df["Marks"] > 80]
print("\nStudents Scoring Above 80:")
print(high_scorers)

# 6. Average Attendance
print("\nAverage Attendance:", df["Attendance"].mean())

# 7. Sort by Marks
sorted_df = df.sort_values(by="Marks", ascending=False)
print("\nStudents Sorted by Marks:")
print(sorted_df)
