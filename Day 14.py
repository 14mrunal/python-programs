
# perform arithmatic operation on array
import numpy as np
a=np.array([1,2,3])
b=np.array([4,5,6])
print(a+b)

a=np.array([1,2,3])
b=np.array([4,5,6])
print(a-b)

a=np.array([1,2,3])
b=np.array([4,5,6])
print(a*b)

a=np.array([1,2,3])
b=np.array([4,5,6])
print(a/b)

a=np.array([1,2,3])
b=np.array([4,5,6])
print(b/a)

a=np.array([1,2,3])
b=np.array([4,5,6])
print(b%a)

a=np.array([1,2,3])
b=np.array([4,5,6])
print(a**2)

a=np.array([1,2,3])
b=np.array([4,5,6])
print(a+10)


import numpy as np
a=np.array([[1,2],[3,4]])
b=np.array([[5,6],[7,8]])
print(a@b) # 1st formula to print mul of 2-D array
print(np.matmul(a,b))# 2nd formula to print mul of 2-D array


# print value of sin,con,tan
import numpy as np
print(np.exp([1,2]))

arr=np.array([0,np.pi/2,np.pi])
print(np.sin([arr]))


import numpy as np
arr=np.array([1,4,9,1,4,9,1])
print(arr.sum()) # addition of all element
print(arr.mean()) # sum divided of all element
print(arr.max()) # maximum value of all element
print(arr.min()) # minimum value of all element
print(arr.argmin()) # index of minimum value
print(arr.argmax()) # index of maximum value
print(np.sort(arr)) # print ascending order
print(np.unique(arr)) # unique value of given array
print(np.sqrt(arr))  # square root
print(np.square(arr)) # square of every element in the given array


# perform indexing on array
import numpy as np
arr=np.array([1,4,9,1,4,9,1])
print(arr[2])
print(arr[5])
print(arr[-1])
print(arr[-2])

# perform slicing on 1-D array
import numpy as np
arr=np.array([5,6,5,1,2,3,4])
print(arr[0:4])
print(arr[3:5])
print(arr[3: ])
print(arr[ :4])
print(arr[ : ])

print(arr[-5:-3])
print(arr[2:6:1])
print(arr[-6:-2])
print(arr[0:5:2])


# perform indexing on 2-D array
import numpy as np
arr=np.array([[1,2,3],[4,5,6],[7,8,9]])
print(arr[0:2])
print(arr[0:2,0:1])
print(arr[1: , :2])
print(arr[2: , 1:3])









































