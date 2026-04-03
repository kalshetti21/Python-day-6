import numpy as np
image = np.random.randint(0,256,(5,5)) #take the random element between 0 to 256 
bright = image+30 #increas the image size by 30
bright = np.clip(bright,0,255) #clip is used to pixel value stay betwen 0 t0 255
avg_b = np.mean(bright) #calculate the mean value 
print(image) #print the image matrix 
print(bright) #print bright matrix 
print(avg_b) #print average of the bright matrix
