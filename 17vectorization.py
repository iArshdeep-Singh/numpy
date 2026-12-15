import numpy as np

# Vectorization
# Vectorization in NumPy refers to applying operations on entire arrays without using explicit loops.
# These operations are internally optimized using fast C/C++ implementations, making numerical computations more efficient and easier to write.

matrix01 = np.array([1, 3, 5, 7])
matrix02 = np.array([2, 4, 6, 8])


# Add a number to each element
print(matrix01 + 3)


# Adding 2 arrays element-wise
print(matrix01 + matrix02)


# Element-wise scalar multiplication
print(matrix01 * 2)


# Logical Operations on arrays
res = matrix01 < 3
print(res)


# Matrix Operations using vectorization
dot = np.dot(matrix01, matrix02) # returns 'dot product'
print(dot)