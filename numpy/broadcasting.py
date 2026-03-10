# broadcasting :- is a powerful mechanism that allows numpy to work with arrays of different shapes when performing arithmetic operations. It automatically expands the smaller array to match the shape of the larger array, making it possible to perform element-wise operations without explicitly reshaping the arrays.
import numpy as np

# example of broadcasting
prices = np.array([100, 200, 300, 400, 500])
discount = 15 
discounted_prices = prices - (prices * discount / 100) # broadcasting the discount value to each element in the prices array
print(discounted_prices) # [85. 170. 255. 340. 425.]



