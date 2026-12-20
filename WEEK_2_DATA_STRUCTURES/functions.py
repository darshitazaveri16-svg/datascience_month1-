
# 1. Simple Function
def greet():
    print("Welcome to Data Science")

greet()

# 2. Function with Parameters
def add(a, b):
    return a + b

print("Addition:", add(10, 20))

# 3. Sum of Squares
def sum_of_squares(numbers):
    return sum(x * x for x in numbers)

print("Sum of Squares:", sum_of_squares([1, 2, 3, 4]))

# 4. Map Function
numbers = [1, 2, 3, 4, 5]
result = list(map(lambda x: x * x, numbers))
print("Map:", result)

# 5. Filter Function
result = list(filter(lambda x: x % 2 == 0, numbers))
print("Filter:", result)

# 6. Reduce Function
from functools import reduce

result = reduce(lambda a, b: a + b, numbers)
print("Reduce:", result)
