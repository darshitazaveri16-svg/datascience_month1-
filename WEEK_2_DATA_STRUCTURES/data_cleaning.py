
students = [
    {"name": "Amit", "marks": 85},
    {"name": "Riya", "marks": 90},
    {"name": "Amit", "marks": 85},
    {"name": "Karan", "marks": 75},
    {"name": "Neha", "marks": None},
    {"name": "Raj", "marks": 60}
]

print("Original Dataset:")
print(students)

# Remove Duplicate Records
cleaned_data = []

for student in students:
    if student not in cleaned_data:
        cleaned_data.append(student)

# Remove Missing Values
cleaned_data = [
    student for student in cleaned_data
    if student["marks"] is not None
]

# Filter Students with Marks Above 70
filtered_data = [
    student for student in cleaned_data
    if student["marks"] > 70
]

print("\nCleaned Dataset:")
print(cleaned_data)

print("\nStudents with Marks Above 70:")
print(filtered_data)
