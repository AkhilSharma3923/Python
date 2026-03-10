# split 
import numpy as np
arr = np.array([1, 2, 3, 4, 5, 6])
new_arr = np.split(arr, 3) # split the array into 3 equal parts
print(new_arr) # [array([1, 2]), array([3, 4]), array([5, 6])]

