import numpy as np
arr=np.array([[23,11,23,12,11],[90,5,64,56,75]])

print("col sum : ",arr.sum(axis=0)) #col
print("row sum : ",arr.sum(axis=1)) #row

# col sum :  [113  16  87  68  86]
# row sum :  [ 80 290]