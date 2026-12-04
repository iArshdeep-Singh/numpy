import numpy as np

arr = np.array(('a', 'e', 'i', 'o', 'u'))

print(arr[0])
print(arr[1] + arr[3])


# To access elements from 2-D and 3-D arrays, comma separated integers can be used, representing the dimension and the index of the element.
two_d_array = np.array([['a', 'e', 'i', 'o', 'u'], [1, 3, 5, 7, 11]])

print(two_d_array[0, 3], " and ", two_d_array[1, 3])


# Negative indexing: Array elements can also be accessed via negative indexing, where last element of an array has '-1' (not 0 or -0) index number.
print(arr[-1])
print(two_d_array[-1, -3])
