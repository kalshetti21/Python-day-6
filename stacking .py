import numpy as np 
a = np.array([[80,85], #creat the matrix a
[70,75]])
b = np.array([[78,82],#creat the matrix b 
[68,72]])
c = np.array([[60,65], #creat the matrix c 
[90,95]])
h_stack = np.hstack((a,b)) #perform horizontal stacking 
print(h_stack)
v_stack = np.vstack((a,c)) #perform the vertical stacking 
print(v_stack)