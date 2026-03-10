# stacking 
# vstack() :- stack arrays in sequence vertically (row wise)
# hstack() :- stack arrays in sequence horizontally (column wise)

import numpy as np
arr1 = np.array([1, 2, 3])
arr2 = np.array([4, 5, 6])

# row wise stacking
vstack_arr = np.vstack((arr1, arr2)) # stack arr1 and arr2 row wise
print(vstack_arr) # [[1 2 3] [4 5 6]]
# column wise stacking
hstack_arr = np.hstack((arr1, arr2)) # stack arr1 and arr2 column wise
print(hstack_arr) # [1 2 3 4 5 6]