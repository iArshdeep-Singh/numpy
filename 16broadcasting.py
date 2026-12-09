import numpy as np

# BROADCASTING
# Broadcasting in NumPy means performing arithmetic operations on arrays of different shapes without manually converting them into the same shape.
# In simple words, NumPy automatically adjusts how smaller arrays behave so that operations can be performed between compatible arrays.
# Streching the shape of smaller so that they match the shape of bigger array.

# BROADCASTING RULES
# NumPy compares the shapes of the arrays from the end (right to left), and follows these rules:

# -> If shapes are equal, they are compatible (like (2, 3) and (2, 3) both has same dimension).
matrix01 = np.array([[1, 2, 3], [1, 2, 3]])
matrix02 = np.ones([2, 3], dtype=int)
print(matrix01 + matrix02)


# -> If one is 1, it can be stretched to match the other. For example if A = [[1, 2, 3], [4, 5, 6]] and B = [5], then B is considered as [[5, 5, 5], [5, 5, 5]], then both arrays get calculated
matrix = np.array([[1, 2, 3],[4, 5, 6]])
one = [5]
print(matrix + one)


# -> If shapes are different and not 1 or equal --> Error
