import numpy as np

vec1 = np.array([5.0, 1.0, 2.0, 3.0, 4.0])
vec2 = np.array([1.0, 5.0, 2.0, 3.0, 4.0])
vec_res = np.zeros(5)

for i in range(5):

    if vec1[i] > vec2[i]:
        vec_res[i] = 1 
    else: 
        vec_res[i] = 0

print(vec_res)