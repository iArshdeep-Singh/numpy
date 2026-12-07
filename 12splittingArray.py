import numpy as np

# ARRAY SPLITTING

arr = np.array([[1, 5, 9, 13], [2, 6, 10, 14], [3, 7, 11, 15], [4, 8, 12, 16]])


# split(array, number_of_splits): splits array into specified numbers passed to 'split()' function as second argument.
# NOTE: Always set 'number_of_splits' according to the requested number of equal parts in an array, for example if an array has 5 elements then it cannot be divided into 2 parts.
# In other words, the basic requiremtn is the arrays is able to divide itself into equal parts
print(np.split(arr, 2))
# print(np.split(arr, 3)) # cause error


# vsplit(): splits array vertically (row-wise).
print(np.vsplit(arr, 2)) # array will be divided into 2 rows


# hsplit(): splits array horizontally (column-wise).
print(np.hsplit(arr, 2)) # array will be divied into 2 columns