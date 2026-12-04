import numpy as np

arr = np.array((0, 1, 2, 3, 4, 5, 6, 7, 8, 9))

# Whenever an array is stored to other variable and some changes are applied then original array also will be affected, to handle this problem 'copy()' is used. 
# In more technical terminology 'view' can affect original array, wherease whenever a copy is created, oiriginal is going to remain unchanged

# view
view = arr[1:5]
view[0] = -1 # original array will also be affected
print(view)
print(arr)


# copy
copy = arr[-1:-5:-1].copy()
copy[-1] = -6 # original array will remain unchanged
print(copy)
print(arr)