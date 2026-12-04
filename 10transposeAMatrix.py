import numpy as np

arr = np.array([[0, 1, 2, 3, 4], [5, 6, 7, 8, 9]])

# A transpose matrix mean a matrix created by interchanging its rows and columns.
# In simple terms, rows become columns, and columns become rows.
# It is done by using 'transpose()' function
print(arr)
transposed = arr.transpose()
print(transposed) # rows and columns will be interchanged


# swapaxes(array, axis1, axis2): is used to swap two specified axes (dimensions) of an array.
# 'axis1' will be swaped with 'axis2'
# 'swapaxes()' is very useful to revert transposed matrix.
print(transposed.shape)
swaped = np.swapaxes(transposed, 0, 1)
print(swaped)
swapedAgain = np.swapaxes(swaped, 0, 1)
print(swapedAgain)