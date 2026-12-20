
# 1. List
numbers = [10, 20, 30, 40, 50]
numbers.append(60)
print("List:", numbers)

# 2. Tuple
fruits = ("Apple", "Banana", "Mango")
print("Tuple:", fruits)

# 3. Dictionary
student = {
    "name": "Amit",
    "age": 21,
    "course": "Data Science"
}
print("Dictionary:", student)

# 4. Set
colors = {"Red", "Blue", "Green", "Red"}
print("Set:", colors)

# 5. List Comprehension
squares = [x * x for x in range(1, 6)]
print("Squares:", squares)

# 6. Filtering Even Numbers
even = [x for x in range(1, 21) if x % 2 == 0]
print("Even Numbers:", even)
