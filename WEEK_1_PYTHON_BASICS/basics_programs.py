# WEEK 1: PYTHON BASICS

# 1. Variables and Data Types
name = "Darshita"
age = 20
height = 5.4
is_student = True

print("Name:", name)
print("Age:", age)
print("Height:", height)
print("Student:", is_student)

# 2. Arithmetic Operators
a = 20
b = 10

print("\nArithmetic Operations")
print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Modulus:", a % b)

# 3. Input and Output
num = int(input("\nEnter a number: "))
print("Square:", num ** 2)

# 4. Conditional Statements
if num > 0:
    print("Positive Number")
elif num < 0:
    print("Negative Number")
else:
    print("Zero")

# 5. For Loop
print("\nFor Loop")
for i in range(1, 6):
    print(i)

# 6. While Loop
print("\nWhile Loop")
count = 1

while count <= 5:
    print(count)
    count += 1