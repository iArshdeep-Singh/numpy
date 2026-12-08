import numpy as np

# AGGREGATE FUNCTION

arr = np.array((1, 2, 3, 5, 6, 7, 8, 9))

# sum(array): returns sum of all elements of an array
print(np.sum(arr))


# mean(): returns average
print(np.mean(arr))


# median(): returns middle value
print(np.median(arr))


# std(): returns standard deviation
# Standard deviation measures how spread out the values in a dataset are from their mean (average).
# Standard deviation tells us whether numbers are close to their average or far away from it.
print(np.std(arr))


# var(): measures the average of squared (satandarDeviation²) distances from the mean (average).
print(np.var(arr))


# min(): returns minimun value of an array
print(min(arr))


# max(): returns maximum value of an array
print(max(arr))


# MATRIX CALCULATION

matrix = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])

# sum(matrix, axis=0|1): if axis is set to 0, then it returns sum of rows, and similarly if set '1' then retruns sum of coulmns
print(np.sum(matrix, axis=0))
print(np.sum(matrix, axis=1))

# LITERAL MEANING OF CUMULATIVE
# Cumulative means increasing or adding up over time by combining new amounts, effects, or parts with what came before.

# cumsum(): returns cumulative product, means running total
# keeping a running total or running result as array is traversed.
print(np.cumsum(arr))


# cumprod(): returns cumulative product
# multiplies each element by its all preceding elements.
print(np.cumprod(arr))