import numpy as np 
import matplotlib.pyplot as plt

matriz_adjacencias = np.zeros((5, 5))

coordenadas = np.array([
    [0.0, 0.0],  
    [1.0, 1.0], 
    [0.1, 0.1],
    [1.0, 0.1],
    [0.1, 1.0]
])

def adicionar_aresta(matriz_adjacencias, no_origem, no_destino):
    # adiciona uma aresta bidirecional entre dois nos.
    matriz_adjacencias[no_origem, no_destino] = 1 
    matriz_adjacencias[no_destino, no_origem] = 1

def remover_aresta(matriz_adjacencias, no_origem, no_destino):
    # remove a aresta 
    matriz_adjacencias[no_origem, no_destino] = 0
    matriz_adjacencias[no_destino, no_origem] = 0

def deletar_no(matriz_adjacencias, coordenadas, no_a_deletar):
    # remove a linha e a coluna do nó na matriz de adjacências
    matriz_adjacencias = np.delete(matriz_adjacencias, no_a_deletar, axis=1)
    matriz_adjacencias = np.delete(matriz_adjacencias, no_a_deletar, axis=0)

    # remove a linha de coordenadas correspondente
    coordenadas = np.delete(coordenadas, no_a_deletar, axis=0)
    
    return matriz_adjacencias, coordenadas


def plotar_rede(matriz_adjacencias, coordenadas):
    plt.figure()
    plt.scatter(coordenadas[:, 0], coordenadas[:, 1], s = 200, color='black')

    #plota as aretas > 
    num_nos = matriz_adjacencias.shape[0]
    for i in range(num_nos):
        for j in range(i, num_nos):
            # caso faca a conexao dos 2, existe uma aresta
            if matriz_adjacencias[i, j] == 1:
                x_coords = [coordenadas[i, 0], coordenadas[j, 0]]
                y_coords = [coordenadas[i, 1], coordenadas[j, 1]]

                plt.plot(x_coords, y_coords, color='blue')

    for i in range(num_nos):
        plt.text(coordenadas[i, 0], coordenadas[i, 1] + 0.05, str(i),
                 ha='center', va='bottom', fontsize=12)
    
    plt.title('representacao de rede')
    plt.xlabel('coordenada X ')
    plt.ylabel('coordenada Y')
    plt.grid(True)
    plt.show()

#adiciona aresta
adicionar_aresta(matriz_adjacencias, 0, 3)
plotar_rede(matriz_adjacencias, coordenadas)

#deleta no
matriz_adjacencias, coordenadas = deletar_no(matriz_adjacencias, coordenadas, 3)
plotar_rede(matriz_adjacencias, coordenadas)





adicionar_aresta(matriz_adjacencias, 0, 3)
print("Matriz após adicionar a aresta:")
print(matriz_adjacencias)

matriz_adjacencias, coordenadas = deletar_no(matriz_adjacencias, coordenadas, 3)
print("\nMatriz após deletar o nó 3:")
print(matriz_adjacencias)
print("\nCoordenadas após deletar o nó 3:")
print(coordenadas)