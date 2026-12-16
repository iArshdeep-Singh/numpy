import numpy as np

# Handling Missing values
# Missing values mean data is absent, unavailable, unknown, or not recoreded in a dataset.
# Missing values appear when some entries in dataset are left blank, marked as NaN.
# None or special strings like 'unknown'.
# If missing values are not handled properly, they can reduce accuracy, create bias and break algorithms that require complete data.
# Whenever 'np.nan' is used for missing values in a numpy array then it generally and automatically converts all the elements of the array to floats.


# NumPy commonly uses 'np.nan' to represent missing numerical data.
arr = np.array([1, 2, 3, np.nan, 5, 6, 7, np.nan, 9]) 
print(arr) # np.nan is shown as 'nan' in output on prompt


# np.isnan(array): identifies NaN values and returns array with boolean values, if an array has NaN then it returns 'True' otherwise 'Falase'
print(np.isnan(arr))


# np.isnan(array).sum(): counts all missing values in an array and returns total number of missing values
print(np.isnan(arr).sum())


# np.where(np.isnan(array)): is used to find the position of missing values in an array
print(np.where(np.isnan(arr))) # returns positions/indices


# REPLACING MISSING VALUES
# np.nan_to_num(array, nan=any_number): replaces all NaN/missing values with any number which set as 'nan=1' and then passed as second argument to the nan_to_num() function.
# result = np.nan_to_num(arr, nan=0)
result = np.nan_to_num(arr, nan=8)
print(result)


# IMPUTATION
# Imputation means filling missing values with estimated or calculated values instead of deleting them, like mean, median etc.

# np.nanmean(array): calculates mean ignoring NaN, and returns mean, that mean can be replaced with NaN values.
numbers = np.array([1, 3, np.nan, 7, 11, np.nan, 13])
mean = np.nanmean(numbers)
numbers[np.isnan(numbers)] = mean # it's called mean imputation
print(numbers)


# Forward filling and backward filling
# Forward filling uses the previous available value, for example [1, 2, np.nan, 4, 5] after forward filling -> [1, 2, 2, 4, 5]
# Backward filling uses the next available value, for example [1, 2, np.nan, 4, 5] after backward filling -> [1, 2, 4, 4, 5]
# NumPy doesn't have dedicated ffill() and bfill() functions like Pandas, but can be implemented these methods using NumPy operations.


# REMOVE MISSING VALUES
# array[~np.isnan(array)]: removes NaN values from an array. Here np.isnan(array) identifies all the NaN values (returns Boolean mask), and preceded by '~' (tilde operator) that rerverse the Boolean mask, changing 'True' to 'False' and 'False' to 'True'. As a result, only the elements that are not NaN are selected and stored in a new array, which can then be assigned to a variable.
nums = np.array([2, np.nan, 6, 8, np.nan])
res = nums[~np.isnan(nums)]
print(res)


# NOTE: NaN is not equal to itself.
x = np.nan
print(x == x) # returns False
print(np.isnan(x)) # returns True


# MISSING VALUES IN 2D ARRAY
# axis=0: Calculates column-wise
# axis=1: Calculates row-wise
data = np.array([[20, 20000], [21, 25000], [19, np.nan], [np.nan, 15000], [23, 12000]]) # first column reprents age, secodn represents salary
print(np.isnan(data)) # returns NaN values as Boolean mask
print(np.isnan(data).sum()) # counts all NaN
print(np.isnan(data).sum(axis=0)) # counts missing values in each column
print(np.isnan(data).sum(axis=1)) # counts missing values in each row
print(np.nanmean(data, axis=0)) # returns mean/average of [age, salary]


# OTHER BUILT-IN FUNCTIONS
# np.nanmedian(array): calculates median ignoring NaN.
# np.nanstd(array): calculates standard deviation ignoring NaN.
# np.nansum(array): calculates sum ignoring NaN.
# np.nanmin(array): calculates minimum ignoring NaN.
# np.nanmax(array): calculates maximum ignoring NaN.