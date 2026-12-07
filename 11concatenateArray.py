import numpy as np

numbers = np.array(((1, 2, 3, 4, 5), (-1, -2, -3, -4, -5)))
letters = np.array([['A', 'B', 'C', 'D', 'E'], ['a', 'b', 'c', 'd', 'e']])

# Array concatenation means joining multiple arrays


# concatenate((first_array, other_array)): combines two arrays
print(np.concatenate((numbers, letters)))

# vstack(): concatenates arrays vertically, meaning one array is placed below another array (row-wise).
print(np.vstack((numbers, letters)))


# hstack(): combines arrays horzontally, meaning one array is placed besides another array (column-wise).
print(np.hstack((numbers, letters)))


# stack((first_array, second_arrays), axis = 0|1): is another built-in function joins arrays along a new axis.
# Here if 'axis' is set to '0', elements are stacked vertically (row-wise), and if set to '1', stacked horizontally (column-wise)
# NOTE: By default 'axis' is set to '0'
print(np.stack((numbers, letters), axis=0))
print(np.stack((numbers, letters), axis=1))