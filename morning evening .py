import numpy as np
morning = np.array([[10,20,30]
,[20,40,60]])
evening = np.array([[20,30,40],
[60,40,20]])
avg = np.mean(morning,axis = 0)
print(avg)
diff = evening - morning
print(diff)
mul = evening * morning
print(mul)
print(np.max(avg))