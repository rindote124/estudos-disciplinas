import numpy as np 

L = [10,100,500,1000]
for i in range(len(L)):
    matriz = np.random.rand(L[i], L[i]) #l e c, de linhas e colunas( bidimensao )
    np.mean(matriz)
    print(np.mean(matriz))