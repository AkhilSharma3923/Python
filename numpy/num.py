# numpy :- used for numerical computing , work with nummber arrays and matrices , perform mathematical operations on them, easily handle large datasets and perform complex calculations efficiently. Speed is very fast , use less memory than python lists and do fast matherical operation 
# array is a collection of items stored at contiguous memory locations. It is a data structure that can hold multiple values of the same type. Arrays are used to store and manipulate large amounts of data efficiently. They provide a way to organize and access data in a structured manner, allowing for efficient storage and retrieval of information. Arrays can be one-dimensional (1D), two-dimensional (2D), or multi-dimensional, depending on the number of dimensions they have. They are commonly used in programming languages like Python, C++, Java, and many others for various applications such as scientific computing, data analysis, and machine learning.

# 1d array :- it is a one-dimensional array which is a list of elements arranged in a single row. It can be created using the numpy library in python. It is also known as a vector. It can be created using the np.array() function and passing a list of values as an argument. For example, arr = np.array([1, 2, 3, 4, 5]) creates a 1D array with the values 1, 2, 3, 4, and 5. We can access the elements of a 1D array using their index, where the index starts from 0. For example, arr[0] will give us the first element of the array which is 1.

arr_1d = np.array([1, 2, 3, 4, 5])
print(arr_1d) # [1 2 3 4 5]

# 2d array :- it is a two-dimensional array which is a list of lists arranged in rows and columns. It can be created using the numpy library in python. It is also known as a matrix. It can be created using the np.array() function and passing a list of lists as an argument. For example, arr = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]]) creates a 2D array with the values arranged in three rows and three columns. We can access the elements of a 2D array using their row and column index, where the index starts from 0. For example, arr[0][0] will give us the first element of the first row which is 1.
array_2d = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
print(array_2d)

import numpy as np


temperature = np.array([30, 25, 28, 32, 27])
average_temperature = np.mean(temperature)
print("Average Temperature:", average_temperature)


# full(shape,value)

full_array = np.full((3, 3), 7)
print(full_array)
# ones(shape)
ones_array = np.ones((2, 4))
print(ones_array)

# zeros(shape)
zeros_array = np.zeros((3, 5))
print(zeros_array)

# arrange(start, stop, step)
arrange_array = np.arange(0, 10, 2)                 
print(arrange_array)

# creating identity matrix
identity_matrix = np.eye(4)
print(identity_matrix)