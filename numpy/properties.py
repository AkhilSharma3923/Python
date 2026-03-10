# shape,size, type 
import numpy as np
arr = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
print(arr.shape) # (3, 3) ; gives the number of rows and columns
# size 
print(arr.size) # 9 ; gives the total number of elements in the array
# ndim
print(arr.ndim) # 2 ; gives the number of dimensions of the array
# dtype
print(arr.dtype) # int32 ; gives the data type of the elements in the array
# astype
arr_float = arr.astype(float) # converts the data type of the elements in the array to float
print(arr_float) 