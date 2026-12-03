import numpy as np

# Array reshaping is all about changing the shape of an array without changing the data. For example change 3x4 to 2x3
# Array reshaping can change number of dimensions, rows and columns, but cannot change the total number of elements.
# Array reshaping is done by the help of 'reshape()', 'ravel()' and 'flatten()' functions.

arr = np.array([-8, -7, -6, -5, -4, -3, -2, -1, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9])
print(arr.size)

# reshape(dim1, dim2,...so on): used to create 2d and 3d array or distribute in row and columns from an array (any dimension)
reshaped = arr.reshape(2, 9) # here elements would be distributed in 2d array with 2 rows and 9 columns 
print(reshaped)
print(reshaped.reshape(2, 3, 3)) # 3d array 


# Both ravel() and flatten() converts multi-dimensional array into single dimensional array.
# Note: Although these function same but there is a difference explained below


# ravel(): converts multi-dimensional array into 1d array, returning a view when possible. So if array is stored in a variable and then apply some changes on it then original array will also changed.
# In simple terms, 'ravel()' tries to avoid creating extra copies of data to save memory and improve efficiency, but if the array's memory doesn't allow it NumPy creates a copy instead. 
raveled = reshaped.ravel()
raveled[0] = 100 # will also change the original array
print(arr)
print(raveled)


# flatten(): also converts multi-dimensional array to 1d array, but returns a copy, so if some changes are applied on flatten array then original array won't be changed unlike 'ravel()'
flattened = reshaped.flatten()
flattened[-1] = 200 # won't change the original array
print(arr)
print(flattened)