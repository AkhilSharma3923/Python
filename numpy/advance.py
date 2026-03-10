# np.insert 
import numpy as np
arr = np.array([1, 2, 3, 4, 5])
new_arr = np.insert(arr, 2, 10) # insert 10 at index 2
print(new_arr) # [ 1  2 10  3  4  5]
# insert in 2d array
arr_2d = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
new_arr_2d = np.insert(arr_2d, 1, 10, axis=0) # insert 10 at index 1 along the rows
print(new_arr_2d) # [[ 1  2  3] [10 10 10] [ 4  5  6] [ 7  8  9]]
new_arr_2d = np.insert(arr_2d, 1, 10, axis=1) # insert 10 at index 1 along the columns
print(new_arr_2d) # [[ 1 10  2  3] [ 4 10  5  6] [ 7 10  8  9]]



# np.append
arr = np.array([1, 2, 3, 4, 5])
new_arr = np.append(arr, 10) # append 10 at the end of the array
print(new_arr) # [ 1  2  3  4  5 10]


# concatenate
arr1 = np.array([1, 2, 3])
arr2 = np.array([4, 5, 6])
new_arr = np.concatenate((arr1, arr2)) # concatenate arr1 and arr2
print(new_arr) # [1 2 3 4 5 6]


# delete
arr = np.array([1, 2, 3, 4, 5])
new_arr = np.delete(arr, 2) # delete the element at index 2
print(new_arr) # [1 2 4 5]