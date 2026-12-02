# To create an 'ndarray', a list, tuple or any array-like datatype can be passed into the 'array()' method, and it will be converted into 'ndarray'.
import numpy as np

arr = np.array([1, 3, 5, 7, 11])
arr = np.array((1, 3, 5, 7, 11)) # use 'Tuple' to create a numpy array
arr = np.array(13) # use 0 dimensional array
arr = np.array([[1, 3, 5], [11, 13, 17]]) # use 2 dimensional array
arr = np.array([[[11, 13, 17], [111, 113, 117]]]) # use 3 dimensional array

print(arr)
print(type(arr))

# NumPy PROVIDES THE 'ndim' ATTRIBUTE THAT RETURNS AN INTEGER THAT TELLS, HOW MANY DIMENSION THE ARRAY HAVE
print(arr.ndim)

# CREATE AN ARRAY WITH 5 DIMENSIONS AND VERIFY THAT IT HAS 5 DIMENSIONS
arr = np.array(['a', 'bee', 3], ndmin=5)
print(arr)
print(arr.ndim)


# arange(start, stop, step): is used to create range of numbers, between 'start' and 'stop', or a given range
# 'start' value is included
# 'stop' value isn't included
# 'step' value is telling, how many numbers to jump, by default it is set to '1'
arr = np.arange(1, 11)
arr = np.arange(0, 10, 2)
print(arr)


# linspace(start, stop, number of values): helps to create evenly spaced numbers between two numbers. Here number of values is set to '50' if not passed.
# linspace(start, stop, num=50) == linspace(start, stop)
arr = np.linspace(0, 100, num=6)
arr = np.linspace(0, 100, 50)
arr = np.linspace(0, 1, dtype=int)
print(arr)


# logspace(start, stop, number of values/powers [default: 50]): Numbers increase by multiplying by the same amount each time. (example 10^1, 10^2, 10^3...)
arr = np.logspace(1, 4, 4)
print(arr) 


# zeros(numeber of zeros): creates an array full of zeros. 
# Another great use of zeros() is to create matrix of zeros(), if number of values is passed in pair like zeros([rows, columns])
# Any number of dimension of array can be created.
arr = np.zeros(5)
arr = np.zeros([2, 3])
print(arr)


# ones(number of ones, datatype [default: float]): create an array full of ones, unlike zeros(), also any number of dimensions of array can be creating by passing required number of arguments
arr = np.ones(7)
arr = np.ones([3, 4], dtype=int)
print(arr)


# full(number of value, value): creates an array full of any value, and any dimension of array can be created, syntax: full([rows, columns], value)
arr = np.full(9, 3)
arr = np.full([2, 5], 7)
print(arr)


# empty(): uninitialized array -> creates an array without setting any values
arr = np.empty([4, 2])
print(arr)