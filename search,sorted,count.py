import numpy as np
a = np.array([1,2,3,4,5]) #creat the 1d array
serch = 2 #search element 
c = 2 #count of the element 
b = 5 
print(np.where(a == serch)[0]) #print the index of the found elementb
print(np.count_nonzero(a == c)) #print the count of the element except zeros 
c1 = a + b #addition of the element
print(c1) #print the matrix 
d = np.sort(a) #sorte the element 
print(d) #print the sorted matrix 
