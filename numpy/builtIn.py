# builtin 
# nan
import numpy as np
arr = np.array([1, 2, np.nan, 4, 5])
print(arr) # [ 1.  2. nan  4.  5.]
print(np.isnan(arr)) # [False False  True False False]

# 