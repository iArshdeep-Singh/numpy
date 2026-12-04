import numpy as np

arr = np.array(('a', 'e', 'i', 'o', 'u'))
matrix = np.array([['a', 'e', 'i', 'o', 'u'], [1, 3, 5, 7, 11]])

# INDEXING

print(arr[0])
print(arr[1] + arr[3])


# To access elements from 2-D and 3-D arrays, comma separated integers can be used, representing the dimension and the index of the element.
print(matrix[0, 3], " and ", matrix[1, 3])


# Negative indexing: Array elements can also be accessed via negative indexing, where last element of an array has '-1' (not 0 or -0) index number.
print(arr[-1])
print(matrix[-1, -3])


# SLICING
# Slicing means accessing a piece or a slice from an array or a list.
# array[start : end : step]: Here 'start' is starting index, 'end' is ending index (NOTE: ending index is never included), and step helps to skip steps (optional)
print(arr[0:3]) # 4th element is not going to be included in output
print(arr[0:4:2])


# Negative slicing: array elements also can be accessed via negative index
# NOTE: must pass 'step' value while slicing with negative index. Pass '-1' for skipping one element, and -2 for two elements and so on unlike step values of postive indexes.
print(arr[-1:-4]) # it is going to print '[]' (an empty array) on screen
print(arr[-2:-4:-1])
print(arr[-1:-5:-2])
print(arr[:]) # print all elements
print(arr[:3]) # print elements from '0' index to '3' index (3 index value will not print)
print(arr[2::2]) 
print(arr[::2])
print(arr[-1::]) # will print only last element of the array
print(arr[-1:]) # will also print only last element of the array
print(arr[-1::-1]) # print all elements in negative indexing


# MULTIDIMENSIONAL SLICING
# Multidimensional slicing means accessing a piece or a slice from an array.
# array[first_dim_start:first_dim_end:first_dim_step, second_dim_start:second_dim_end:second_dim_step] : ... so on]
print(matrix[0:1, 1:4])
print(matrix[1:, 1:4])
print(matrix[:, 1:4])
print(matrix[:, -1:-4:-1])


# 'take(array, [start:end])': is a built-in function to perform indexing and slicing
indices = [1, 4]
print(np.take(arr, indices))
