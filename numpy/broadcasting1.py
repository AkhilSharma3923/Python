import numpy as np

arr = np.array([100,200,300,400,500])
result = arr + 50 # broadcasting the value 50 to each element in the array
print(result) # [150 250 350 450 550]

# 2d array broadcasting
arr_2d = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
result_2d = arr_2d + 10 # broadcasting the value 10 to each element in the 2d array
print(result_2d) # [[11 12 13] [14 15 16] [17 18 19]]

# broadcasting with different shapes
arr1 = np.array([1, 2, 3])
arr2 = np.array([[1], [2], [3]])
result_broadcast = arr1 + arr2 # broadcasting arr1 to match the shape of arr
print(result_broadcast) # [[2 3 4] [3 4 5] [4 5 6]]

# matching dimensions for broadcasting
arr1 = np.array([1, 2, 3])
arr2 = np.array([[1], [2], [3]])
result_broadcast = arr1 + arr2 # broadcasting arr1 to match the shape of arr
print(result_broadcast) # [[2 3 4] [3 4 5] [4 5 6]]


# expanding single dimension for broadcasting
arr1 = np.array([1, 2, 3])
arr2 = np.array([[1], [2], [3]])
result_broadcast = arr1 + arr2 # broadcasting arr1 to match the shape of arr
print(result_broadcast) # [[2 3 4] [3 4 5] [4 5 6]]


# incompatible shapes for broadcasting
arr1 = np.array([1, 2, 3])
arr2 = np.array([[1, 2], [3, 4], [5, 6]])
# result_broadcast = arr1 + arr2 # this will raise an error because the shapes are not compatible for broadcasting
