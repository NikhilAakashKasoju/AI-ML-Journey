import numpy as np
'''#create a 1d, 2d array
arr = np.array([1,2,3]) #1d array
arr1 = np.array([[1,2,3],[4,5,6]]) #2d array

#Type of array
print(type(arr))

# fine the shape and dimensions of the arrays
print(arr)
print(arr1)

print(arr.shape) #output in tuple of (rows, columns)
print(arr.ndim) #shows us the dimension of the array for example 1 for 1d array and 2 for 2d array

print(arr1.shape)
print(arr1.ndim)

arr0 = np.zeros((2,3)) #used to get array of zeros with dimensions of 2 rows and 3 columns
arr_ones = np.ones((3,2)) # used to get arr of ones with dim's of 3 rows and 3 columns
print(arr0)
print(arr_ones)

arr_range = np.arange(1,11) # used to get an array of 1 dimension ranging from 1 to 10
print(arr_range)

#indexing and slicing in numpy

arr3 = np.array([[10,20,30],
                [40,50,60],
                [70,80,90]]) # 3d array

print(arr3[0]) # used to get the first row of the array
print(arr3[:,1]) # used to get the second column from all rows
print(arr3[1,2]) # used to get a specific element from the array
print(arr3[-1]) #used to get the last row of the array

#array operations

arrA = np.array([1,2,3])
arrB = np.array([4,5,6])

print(arrA + arrB) # sum of two arrays
print(arrA * arrB) # multiplication of two arrays

print(np.sum(arrA)) # sum of all elements in the array
print(np.sum(arrB)) 

print(np.mean(arrA)) # mean of all elements in the array
print(np.mean(arrB))

print(np.max(arrA)) # max of all elements in the array
print(np.max(arrB))

print(np.min(arrA)) # min of all elements in the array
print(np.min(arrB))

#Axis operation

arr4 = np.array([[1,2,3],
                 [4,5,6]])

print(np.sum(arr4))

print(np.sum(arr4, axis = 1)) # column wise addition is done with axis = 1
print(np.sum(arr4, axis = 0)) # row wise addition is done with axis = 0

arr5 = np.array([2,1,5,3,7,4,6,8])

print(np.sort(arr5))

print(np.lexsort(arr5))

a = np.array([1, 2, 3, 4])
b = np.array([5, 6, 7, 8])

print(np.concatenate((a, b)))

x = np.array([[1, 2], [3, 4]])
y = np.array([[5, 6]])

con_arr = np.concatenate((x,y), axis = 0)

print(con_arr)


a = np.array([1, 2, 3, 4])
print(a.shape)
print(a.ndim)
z = a[np.newaxis, :]
print(z.shape)
print(z.ndim)
print(z)

print("\n")
print("\n")
print("\n")
print("\n")
print("\n")

a = np.array([1, 2, 3, 4, 5, 6])
print(a.shape)
print(a.ndim)
print(a.size)
print(a)


print("\n")
print("\n")
print("\n")
print("\n")

b = np.expand_dims(a, axis=1)
print(b.shape)
print(b.ndim)
print(b.size)
print(b)

print("\n")
print("\n")
print("\n")
print("\n")

c = np.expand_dims(a, axis=0)
print(c.shape)
print(c.ndim)
print(c.size)
print(c)

'''

a = np.array([[1,2,3,4,5,6,7], [8,9,10,11,12,13,14]])
print(a,"\n")
#getting a specific element [r, c]
print(a[1, 5],"\n")
#getting a specific row
print(a[0, :],"\n")
#getting a specific column
print(a[:, 2],"\n")
#[start index : end index : step size]
print(a[0, 1:-1:2],"\n")
#changing content
a[1, 5] = 20
print(a,"\n")
#3d array
b = np.array([[[1,2],[3,4]],[[5,6],[7,8]]])
print(b,"\n")
#get specific element in 3d array (work outside in)
print(b[0,1,1],"\n") #gets us the 1st element from the 1 row of the 1 2d array of the 3d array

print(b[:,0,:],"\n")
print(b[1,1,1]) # from the 2nd array we need 2nd row's 2nd element 
print(b[0,1,:])

# all 0s matrix
print(np.zeros((5)),"\n")
print(np.zeros((2,2)),"\n")
print(np.zeros((2,2,2)),"\n")
print(np.zeros((2,2,2,2)),"\n")

# all ones matrix
print(np.ones(1),"\n")

#any other number
print(np.full((2,2), 99),"\n")

#random decimal numbers 
print(np.random.rand(2,2))
#random int numbers
print(np.random.randint(5, size = (2,2))) # (sequence between the numbers, size)

cha = np.ones((5,5))
print(cha,"\n")

cha[1,1:-1] = 0
cha[-2,1:-1] = 0
cha[2,1:-1] = [0,9,0]

print(cha,"\n")

#in numpy when assigned a different variable to an array it is poiniting to the same array in the memory space so we do copy
cha1 = cha.copy()
print(cha1 + 1,"\n")
print(cha,"\n")

# reorganizing arrays

before = np.array([[1,2,3,4] , [5,6,7,8]])
print(before.shape)

after = before.reshape((4,1,2))
print(after)

#veritcally stacking matrices

v1 = np.array([1,2,3,4,5])
v2 = np.array([6,7,8,9,10])

print(np.vstack((v1,v2,v1)))

#horizontally stacking matrices

h1 = np.ones((2,4))
h2 = np.zeros((2,8))
print(np.hstack((h1,h2)))

#Miscellaeous
#load data from file without pandas

loaded_data = np.genfromtxt("students_numpy.csv", delimiter = ",")
loaded_data = loaded_data.astype("int64")
print(loaded_data)

#boolean masking and advanced indexing
