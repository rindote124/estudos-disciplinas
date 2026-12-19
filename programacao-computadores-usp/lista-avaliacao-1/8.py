import numpy as np 
import matplotlib.pyplot as plt 

def plota_regiao_poligonal(def_arquivotxt):
    meus_pontos = np.loadtxt('def_arquivo.txt.txt')
    #separa as coordenadas x e y 
    x = meus_pontos[: , 0]
    y = meus_pontos[: , 1]
    #fecha o poligono
    x = np.append(x, x[0])
    y = np.append(y, y[0])
    plt.plot(x, y, 'ro') # plota ponto vermelho ( plota os pontos vermelhos no caso, o " o ", e o ponto, e r de red )
    plt.plot(x, y, 'b') # plota linha azul ( conecta os pontos )
    plt.title('regiao poligonal fechada')
    plt.show()
    
plota_regiao_poligonal("def_arquivo.txt.txt")
