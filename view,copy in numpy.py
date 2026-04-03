import numpy as np 
a = np.array([1,2,3,4]) #creat the 1d aaray 
view1 = a.view() #call the function view
view1[0] = 99 #replace first element by 99
print("original array",a)#print the origanal aaray 
print("view aaray",view1) #print the veiw aaray
copy = a.copy() #call the function copy 
copy[1] = 88 #change the element of the first index 
print("origanal array",a) #print the original array 
print("copy array",copy) #print the copy aaray 