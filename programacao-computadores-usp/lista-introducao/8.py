import numpy as np 

N = [10, 100, 1000, 10000, 100000, 1000000]
for i in range(len(N)):
    vet_randomico = np.random.rand(N[i])
    np.mean(vet_randomico)
print(np.mean(vet_randomico))