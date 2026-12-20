
import matplotlib.pyplot as plt

# Sample Data
months = ["Jan", "Feb", "Mar", "Apr", "May"]
sales = [100, 150, 120, 180, 220]

# 1. Line Chart
plt.figure(figsize=(8, 5))
plt.plot(months, sales, marker="o")
plt.title("Monthly Sales")
plt.xlabel("Months")
plt.ylabel("Sales")
plt.grid(True)
plt.show()

# 2. Bar Chart
plt.figure(figsize=(8, 5))
plt.bar(months, sales)
plt.title("Monthly Sales Bar Chart")
plt.xlabel("Months")
plt.ylabel("Sales")
plt.show()

# 3. Scatter Plot
plt.figure(figsize=(8, 5))
plt.scatter(months, sales)
plt.title("Sales Scatter Plot")
plt.xlabel("Months")
plt.ylabel("Sales")
plt.show()

# 4. Histogram
marks = [45, 55, 60, 65, 70, 75, 80, 85, 90, 95]

plt.figure(figsize=(8, 5))
plt.hist(marks, bins=5, edgecolor="black")
plt.title("Student Marks Distribution")
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.show()
