
# 1. Lambda Function
square = lambda x: x * x
print("Square:", square(5))

# 2. Recursion: Factorial
def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)

print("Factorial:", factorial(5))

# 3. Recursion: Sum of Numbers
def sum_numbers(n):
    if n == 0:
        return 0
    return n + sum_numbers(n - 1)

print("Sum:", sum_numbers(5))
