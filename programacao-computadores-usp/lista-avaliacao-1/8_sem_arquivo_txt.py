import numpy as np
import matplotlib.pyplot as plt

def plota_regiao_poligonal():
    # Coloque os pontos diretamente no seu código usando np.array
    meus_pontos = np.array([
        [0.0, 0.0],
        [1.0, 0.0],
        [0.5, 1.0],
        [-0.5, 1.0]
    ])
    
    # O resto do código continua o mesmo
    x = meus_pontos[:, 0]
    y = meus_pontos[:, 1]
    
    x = np.append(x, x[0])
    y = np.append(y, y[0])
    
    plt.plot(x, y, 'ro')
    plt.plot(x, y, 'b')
    plt.title('Região Poligonal Fechada')
    plt.show()

# Chame a função sem passar um nome de arquivo
plota_regiao_poligonal()