import numpy as np

# Conditional Based Operations

arr = np.array([1, 3, 5, 7, 11, 13])
matrix = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])

# where(array logical_operator operand): Find the positions of elements that satisfy a condition or selected values based on a condition.
# where(array logical_operator operand, "if condition is satisfied", "if condition not satisfied"): can also return different values depending on whether a condition is true or false.
print(np.where(arr <= 7, "low", "high"))


# argwhere(): returns row-column positions (indices) for arrays wherever condition is satisfied
indices = np.argwhere(matrix > 5)
print(indices)
print(np.argwhere(arr > 5))


# logical_and(first_condition, second_condition...so on): combines multiple conditions with 'AND'
# returns Boolean mask (returns 'True' if both condition satisfy otherwise 'False')
mask = np.logical_and(arr > 3, arr < 13)
print(mask)
print(arr[mask]) # returns satisfied values


# logical_or(first_condition, second_condition...so on): combines multiple conditions with "OR"
# returns Boolean mask (returns 'True' if either or both conditions satisfy, and if both false then returns 'False')
mask = np.logical_or(arr> 3, arr < 13) 
print(mask)
print(arr[mask])


# nonzero(array): returns indices of all non-zero elements of an array
print(np.nonzero(np.array([0, 1, 0, 2, 0, 5, 0, 7])))