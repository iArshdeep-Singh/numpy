import numpy as np

# DATATYPES
# NumPy arrays do not allow multiple datatypes to be stored
# check NumPy array datatype
arr = np.array([1, 3, 5, 7])
arr = np.array([1.3, 1, 3, 5, 7])
arr = np.array(['string', 1, 3, 5, 7])

print(type(arr))
print(arr)
print(arr.dtype)


# TYPE CASTING