import numpy as np

odds = np.array([1, 3, 5, 7, 9])
evens = np.array([2, 4, 6, 8, 10])
vowels = np.array(['a', 'e', 'i', 'o', 'u'])

# Array concatenation means joining multiple arrays

# concatenate((first_array, other_array)): combines two arrays
combined = np.concatenate((odds, evens))
print(combined)


# v-stack(): 