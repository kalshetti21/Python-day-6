import numpy as np
arr1 = np.array([[1,2],[3,4]]) #creat matrx1 
arr2 = np.array([[4,5],[2,4]]) #creat matrix2
avg = np.mean(arr1,axis = 0) #calculate the mean column wise
avg1 = np.sum(arr1,axis = 1) #calculate the sum row wise
max = np.max(avg1) #calculate the maximun value 
print(max)
traspose = arr1.T #calculate the traspose of matrix
print(traspose) #print the traspose