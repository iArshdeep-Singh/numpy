import numpy as np

# random.rand(number of values [between 0 to 1]): generates random floats (0, 1) array between 0 and 1 from uniform distribution, and also can be created any dimension of array like, random.rand(rows, columns)
arr = np.random.rand(5)
arr = np.random.rand(2, 3)
print(arr)


# random.randn(): generates random floats from standard normal distribution
arr = np.random.randn(4)
arr = np.random.randn(4, 5)
print(arr)


# random.randint(start, stop, size=any_number/dimension_of_array): generates random integers within a particular range
# If size is not passed then it generates only single digit number between the given range
arr = np.random.randint(10, 50)
arr = np.random.randint(10, 50, size=3)
arr = np.random.randint(10, 50, size=[2, 3])
print(arr)
