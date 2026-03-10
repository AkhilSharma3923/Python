# indexing and slicing in numpy
import numpy as np 
arr = np.array([10, 20, 30, 40, 50])
print(arr[0]) # 10 ; gives the first element of the array
print(arr[1]) # 20 ; gives the second element of the array
print(arr[-1]) # 50 ; gives the last element of the array


# slicing in numpy
print(arr[0:3]) # [10 20 30] ; start index is inclusive and end index is exclusive
print(arr[1:4]) # [20 30 40] ; start index is inclusive and end index is exclusive
print(arr[:3]) # [10 20 30] ; start index is 0 and end index is exclusive
print(arr[2:]) # [30 40 50] ; start index is inclusive and end index is the last index of the array
print(arr[::2]) # [10 30 50] ; start index is 0, end index is the last index of the array and step is 2
print(arr[::-1]) # [50 40 30 20 10] ; start index is the last index of the array, end index is 0 and step is -1

# fancy indexing in numpy :- selcting multiple elements from the array using a list of indices creta a copy of the array
 arr1 = np.array([10, 20, 30, 40, 50])
 indices = [0, 2, 4]
    print(arr1[indices]) # [10 30 50] ; gives the elements at the specified indices



# boolean indexing in numpy :- selcting multiple elements from the array using a boolean array of the same shape as the original array creates a copy of the array
arr2 = np.array([10, 20, 30, 40, 50])
print(arr2[arr2 > 25]) # [30 40 50] ; gives the elements that are greater than 25