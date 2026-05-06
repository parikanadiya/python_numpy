import numpy as np
arr=np.array([[1,9,8,33,12,3],[1,32,11,23,1,3]])
print("slicing :",arr[2:5,2:3]) 

#negative slicing
arr1=np.array([1,9,8,33,12,3])
print(arr1[-3:-1])

#row slicing
print(arr[1,1:4])

#2d full slicing
print(arr[0:2,1:4])

#2d indexing
print(arr[1,2])

# C:\Users\anjum\OneDrive\Desktop\Python\numpy_lib>python slicing.py
# slicing : []
# [33 12]
# [32 11 23]
# [[ 9  8 33]
#  [32 11 23]]
# 11