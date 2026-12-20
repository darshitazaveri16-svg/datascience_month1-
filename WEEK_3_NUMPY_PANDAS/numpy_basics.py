
import numpy as np

# 1. Create NumPy arrays
numbers = np.array([10, 20, 30, 40, 50])
print("Array:", numbers)

# 2. Create a 2D array
matrix = np.array([[1, 2, 3], [4, 5, 6]])
print("\n2D Array:\n", matrix)

# 3. Array properties
print("\nShape:", matrix.shape)
print("Dimensions:", matrix.ndim)
print("Data Type:", matrix.dtype)

# 4. Array operations
print("\nAddition:", numbers + 5)
print("Multiplication:", numbers * 2)

# 5. Statistical operations
print("\nMean:", np.mean(numbers))
print("Median:", np.median(numbers))
print("Maximum:", np.max(numbers))
print("Minimum:", np.min(numbers))
print("Sum:", np.sum(numbers))

# 6. Indexing and slicing
print("\nFirst Element:", numbers[0])
print("First Three Elements:", numbers[:3])

