import numpy as np

arr = np.array([1, 3, 5, 7, 11, 13, 17, 19, 23, 29])


# 'nditer()': is used to iterate over numpy arrays, returns elements only. it iterates over all elements regardless how many dimensions it has.
for i in np.nditer(arr):
    print(i, end=" ")


# 'ndenumerate()': returns both index and element value
for index, x in np.ndenumerate(arr):
    print(index, "\t", x, end="\n")

print("------------")

# iterate over multidimensiona array
for index, element in np.ndenumerate([['a', 'i', 'e', 'o', 'u'], [1, 2, 3, 4, 5]]):
    print(index, "\t", element, end="\n")


# 'for' loop iterates over rows if it has rows and columns, whether 'nditer()' iterate over all individual elements
for i in np.array([['a', 'i', 'e', 'o', 'u'], [1, 2, 3, 4, 5]]): # going to print rows
    print(i)