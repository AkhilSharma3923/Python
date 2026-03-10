# reshaping :- changing the shape of an array without changing its data like 1d to 2d or 2d to 1d
import numpy as np
arr = np.array([1, 2, 3, 4, 5, 6])

reshaped_arr = arr.reshape(2, 3) # reshape the array to 2 rows and 3 columns
print(reshaped_arr)


# flattening array :- converting a multi-dimensional array to a one-dimensional array

array_2d = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
flattened_arr = array_2d.flatten() # flatten the 2d array to 1d array
print(flattened_arr)

# ravel :- it is similar to flatten but it returns a view of the original array instead of a copy
array_2d = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
ravel_arr = array_2d.ravel() # ravel the 2d array   
print(ravel_arr) 