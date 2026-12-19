import numpy as np 
import matplotlib.pyplot as plt 

n_passos = 1000
n_trajetorias = 5 

plt.figure()


# loop externo para rodar trajetorias
for i in range(n_trajetorias):
    x = np.zeros(n_passos + 1)
    y = np.zeros(n_passos + 1)

    #loop para simular os passos 
    for j in range(1, n_passos + 1):
        direcao = np.random.randint(4)

        if direcao == 0: #direita
            x[j] = x[j-1] + 1
            y[j] = y[j-1] 
        elif direcao == 1: #esquerda 
            x[j] = x[j-1] - 1
            y[j] = y[j-1]
        elif direcao == 2: #cima
            x[j] = x[j-1]  
            y[j] = y[j-1] + 1
        else:               # baixo
            x[j] = x[j-1] 
            y[j] = y[j-1] - 1 
    plt.plot(x, y)

plt.title(f'simulacao de {n_trajetorias} caminhadas aleatorias em 2d')
plt.xlabel('x')
plt.ylabel('y')
plt.grid(True)
plt.show()