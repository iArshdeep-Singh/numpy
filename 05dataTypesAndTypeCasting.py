import numpy as np

# DATATYPES
# NumPy arrays do not allow multiple datatypes to be stored
# check NumPy array datatype
arr = np.array([1, 3, 5, 7])
arr = np.array([1.3, 1, 3, 5, 7]) # now the rest of elements will be converted to float
arr = np.array(['string', 1, 3, 5, 7]) # also here all other elements will be converted to string

print(type(arr))
print(arr)
print(arr.dtype) # 'dtype' is used to determine the data type of the elements in a NumPy array 

# Datatypes can be set with 'dtype', passed as second element like, arr.numpy([1, 3, 5, 7], dtype=int32 || int64 || float32 || float64 || str_)

arr = np.array([1, 3.5, '5', 7.5], dtype=np.int64)
# arr = np.array([1, 3.5, 'five', 7.5], dtype=np.int64) # it will show error of invalid literal
arr = np.array([1, 3.5, 'five', 'seven point five'], dtype=np.str_)

print(arr)


# TYPE CASTING: Whenever need to convert elements from one datatype to other, it can be done by using 'astype()'. 
# 'astype()' always creates a new array with values converted to the other dataype, it doesn't change the original array.
arr = np.array([1, 3, 5, 7])
print(arr)
print(arr.dtype)

float_array = arr.astype(np.float64) # convert from int to float

print(float_array)
print(float_array.dtype)


# ERRORS
string_array = np.array(['1', 3, 'five', 7.5])
print(string_array)

# int_array = string_array.astype(np.int64) # will show error


# MULT-IDIMENSIONAL ARRAYS
md_array = np.array([[1, '2', 3, 4], [11, '12', 13, 14]])

# 'ndim' is used to check the dimension of an array
print(md_array.ndim)

# 'shape' tells how many columns and rows are in an array
print(md_array.shape)

# 'size' is used to get the product (result of multiplication) of rows and columns or total number of elements from a multi-dimensional array
print(md_array.size)

# 'itemsize' helps to check size of each elements of a multi-dimenstional array.
print(md_array.itemsize)