import numpy as np
matrix = np.array([[1,2,4,],[5,6,7,],[3,6,7]])
print(matrix)
#sum of all elements
ans=sum(matrix)
print(ans)
for i in matrix:
    for j in i:
        print(j,end=" ")
        print()
#sum of elements present in each row
row_sum= np.sum(matrix,axis=1)
print(row_sum)
col_sum= np.sum(matrix,axis=0)
print(col_sum)
#min element present in the matrix
Minimum = np.min(matrix)
print("Minimum element:",Minimum)
#transpose the given matrix
transpose=matrix.T
print("Original Matrix:")
print(matrix)
print("Transpose Matrix:")
print(transpose)
#bitwise operator
a=5
b=3
print(a&b)
print(a|b)
print(a^b)
print(~a)
#

