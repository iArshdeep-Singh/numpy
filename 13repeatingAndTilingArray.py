import numpy as np

# REPEATING AND TILING

arr = np.array([1, 3, 5, 7])

# repeat(array, number_of_repeats): function repeats each element.
print(np.repeat(arr, 3))


# tile(array, number_of_repeats_of_whole): repeats the whole array by nummber_of_repeats
print(np.tile(arr, 2))