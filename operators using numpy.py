import numpy as np 
a = np.array([[1,2,3],[3,4,5]]) #creat the matrix a 
b = np.array([[5,6,7],[7,8,9]]) #creat the matrix b 
print(a + b) #print addition of the matrix 
print(a - b) #print substraction of matrix
print(a * b) #print multiplication of matrix
print(np.mean(a,axis = 0)) #print the mean by colum wise
print(np.std(a,axis = 0)) #print the stadered deviation colum wise
print(np.median(a,axis = 0)) #print the median 
print(np.bitwise_or(a,b)) #print tge or of a and b
print(np.bitwise_and(a,b)) #print the and of a and b
print(np.bitwise_xor(a,b)) #print xor of a and b 