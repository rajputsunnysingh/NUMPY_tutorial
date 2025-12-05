#CHAPTER 1  NUMPY BASIC

import numpy as np

#1D array
arr = np.array([10,20,24,33,44,23])
print(arr)

#2d array
arr2 = np.array([[1, 2, 3], [4, 5, 6]])
print(arr2)

arr_2d = np.array([[1,2,3],
                  [4,5,6],
                  [7,8,9]])

print(arr_2d)

#multidimensional array

matrix = np.array([[2,3,4],
                  [6,7,8]])
print(matrix)

#creating array from python list 
#np.array=([ele1,ele2,ele3])

arr = np.array([1,2,3,4,5,6,7,5])
print(arr)

#numpy array with default value

arr=np.zeros((3,4)) # 3 rows, 4 column
print(arr)

arr=np.ones((5,8))
print(arr)

filled_arr = np.full((2,2),7)
print(filled_arr)

# creating sequence of numbers in Numpy
#arange()
#arange(start,stop,step)

arr=np.arange(1,10,2)
print(arr)

#creating identity matrices

identity_matrix = np.eye(3)
print(identity_matrix)


# CHAPTER 2  ARRAY PROPERTIES AND OPERATION ON NUMPY 

arr = np.array([[1,2,3],[4,5,6]])
print(arr.shape)   #shape(rows,column)

print(arr.size)    #size = total number of element

print(arr.ndim)  # number of dimension

print(arr.dtype) # datatype of element

print(arr.itemsize) #memory per element

print(arr.nbytes)  #total memory consumed

print(arr.T)  #transpose of array

# ARITHMATIC OPERATION

# ex 1
arr = np.array([[10,20,30]])

print(arr + 5)
print(arr - 5)
print(arr * 2)
print(arr **2)

#ex 2

a = np.array([10,20,30])
b = np.array([1,2,3])

print(a + b)   # [11 22 33]
print(a - b)   # [ 9 18 27]
print(a * b)   # [10 40 90]
print(a / b)   # [10. 10. 10.]
print(a % b)   # [0 0 0]

# AGGREGATE FUNCTIONS

arr = np.array([1,2,3,5,6,7,9,45,33])

print(np.sum(arr))      
print(np.min(arr))      
print(np.max(arr))       
print(np.mean(arr))      
print(np.std(arr))       # Standard deviation
print(np.median(arr))    


# INDEXING - NumPy arrays are zero-indexed, meaning indexing starts from 0.

# 1d array
arr = np.array([10,23,50,60,78,90])

print(arr[0])
print(arr[3])
print(arr[-2])

#2d array

arr = np.array([[1,2,3],
                [4,5,6],
                [7,8,9]])

print(arr[0, 0])   # Element in 1st row, 1st column → 1
print(arr[1, 2])   # 2nd row, 3rd column → 6
print(arr[2, -1])  # 3rd row, last column → 9

#SLICING (Accessing a Range of Elements)

#1d slicing
arr = np.array([10, 20, 30, 40, 50, 60])

print(arr[1:4])    # Elements from index 1 to 3 → [20 30 40]
print(arr[:3])     # From start to index 2 → [10 20 30]
print(arr[3:])     # From index 3 to end → [40 50 60]
print(arr[::2])    # Every 2nd element → [10 30 50]
print(arr[::-1])   # Reverse array → [60 50 40 30 20 10]

#2d slicing

arr = np.array([[2,3,4],
                [5,6,7],
                [8,9,10]])

print(arr[0:2,1:3])

# access entire row or column

print(arr[1, :])   # Entire 2nd row → [5,6,7]
print(arr[:, 0])   # Entire 1st column → [2,5,8]

#boolean indexing

arr = np.array([10, 20, 30, 40, 50])

print(arr[arr > 25])   # [30 40 50]
print(arr[arr % 20 == 0]) # [20 40]


#fancy indexing

arr = np.array([10, 20, 30, 40, 50])
print(arr[[0, 2, 4]])   # [10 30 50]


# RESHAPING AND MANIPULATING ARRAY

# example 1

arr = np.array([1,2,3,44,5,6])
new_arr = arr.reshape(2,3)
print(new_arr)

# example 2

arr = np.array([3,4,5,6,7,8])
new_arr = arr.reshape(3,2)
print(new_arr)

#FLATTEN()- Convert a multidimensional array into 1D array.

arr = np.array([[1,2,3],[4,5,6]])
print(arr.flatten())

#ravel()

arr = np.array([[10,20,30],[40,50,60]])
print(arr.ravel())



# CHAPTER 3 ARRAY MODIFICATION

#1 updating element - we can directly modify element using indexing

arr = np.array([12,34,56,78,90])
arr[2] = 299 # update 3rd element
print(arr)

arr[:2]=[1,2]

print(arr)

#2 modifying in 2d array  use row column indexing

arr = np.array([[1,2,3],
                [4,5,6],
                [7,8,9]])

arr[1,2] = 60       # Row 2, Col 3
arr[0,:] = [10,20,30]  # Modify whole first row
print(arr)

#3 insert element  -  np.insert()

# it returns a new array it does not return the original ones

arr = np.array([10,20,30,40,50])
new_arr = np.insert(arr,2,35) # insert 35 at index 2
print(new_arr)

# for 2d array 

#insert a new row it means axis = 0

arr = np.array([[2,3,4],[5,6,7],[9,8,7]])

new_row = [10,11,12]
new_arr = np.insert(arr,1,new_row,axis = 0)
print(new_arr)

#inserting a new column it means axis = 1

arr = np.array([[2,3,4],[5,6,7],[9,8,7]])

new_column = [10,11,12]
new_arr = np.insert(arr,3,new_column,axis = 1)
print(new_arr)

# DELETE (Remove Row or Column)

#1 delete a row axis will be 0

arr = np.array([[2,3,4],[5,6,7],[9,8,7]])

new_arr = np.delete(arr,1,axis=0)
print(new_arr)

#2 delete a column axis will be 1 

arr = np.array([[2,3,4],[5,6,7],[9,8,7]])

new_arr = np.delete(arr, 0, axis=1)
print(new_arr)

#APPEND - add element at the end

#syntax = np.append(array, values)
#1d array
arr = np.array([2,3,4,5,6])
new_arr = np.append(arr,[8, 9])
print(new_arr)

#2d array
#axis =0 means add a new row

arr = np.array([[1, 2, 3],
                [4, 5, 6]])

new_row = [[7, 8, 9]]
new_arr = np.append(arr, new_row, axis=0)
print(new_arr)

# axis = 1 means add a column

arr = np.array([[1, 2, 3],
                [4, 5, 6]])

new_col = [[10],
           [20]]

new_arr = np.append(arr, new_col, axis=1)
print(new_arr)

# BROADCASTING - Different size ke arrays ko ek saath operation me use karna without explicit looping.

import numpy as np

arr = np.array([1, 2, 3])
new_arr = arr + 5
print(new_arr)

# example 2

a = np.array([[1, 2, 3],
              [4, 5, 6]])

b = np.array([10, 20, 30])

new_array = a + b
print(new_array)

#VECTORIZATION

# ex 1
import numpy as np

a = np.array([1, 2, 3])
b = np.array([4, 5, 6])
result = a + b
print(result)

# ex 2

arr = np.array([1, 2, 3, 4])

print(arr * 2)     # Multiply every element by 2
print(arr ** 2)    # Square every element
print(np.sqrt(arr)) # Find square root

#ex 3

arr = np.array([1, 2, 3, 4])
result = (arr * 2) + 5
print(result)

















               





      







