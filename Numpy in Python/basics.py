import numpy as np

a = np.array([10, 20, 30, 40, 50])

print(a + 10)
print(a * 2)
print(a - 5)
print(a > 30)

b = np.zeros(5)
c = np.ones(4)
d = np.arange(1, 11) # Excluding 11

print(b)
print(c)
print(d)

# Frequently used in Data Analytics
print(a.sum())
print(a.mean())
print(a.max())
print(a.min())


matrix = np.array([
    [1, 2, 3],
    [4, 5, 6]
])
tensor = np.array([
    [[1, 2], [3, 4]],
    [[5, 6], [7, 8]]
])

print(matrix)
print(tensor)


print(matrix.ndim) # Number of dimentions
print(matrix.shape) # Number of rows and columns
print(matrix.size) # Total number of elements
print(matrix.dtype) # Data type of elements


# Indexing
numbers = np.array([
    [10, 20, 30],
    [40, 50, 60]
])

print(numbers[0, 1])  # 20
print(numbers[1, 2])  # 60


# Slicing
num = np.array([10, 20, 30, 40, 50])
print(num[1:4]) # 20, 30, 40

