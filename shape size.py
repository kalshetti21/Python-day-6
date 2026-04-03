import numpy as np
row, colum = map(int, input().split())
element = []
for _ in range(row):
    element.extend(map(int, input().split()))
    array = np.array(element).reshape(row,colum)
    print(array)
    print(array.shape)
    print(array.size)