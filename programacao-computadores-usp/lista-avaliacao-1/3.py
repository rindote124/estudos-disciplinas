import numpy as np 
import matplotlib.pyplot as plt 


def gerar_e_plotar_pontos(num_pontos):
    x_coords = np.random.random(size=num_pontos)
    y_coords = np.random.random(size=num_pontos)

    x_pontos_validos = []
    y_pontos_validos = []

    for i in range(num_pontos):
        x = x_coords[i]
        y = y_coords[i]
        if x >= 0 and y >= 0 and y <= 1 - x:
            x_pontos_validos.append(x)
            y_pontos_validos.append(y)

    
    plt.figure(figsize=(6, 6))
    plt.scatter(x_pontos_validos, y_pontos_validos, s=5)
    plt.title(f'Pontos aleatórios no triângulo (Total: {len(x_pontos_validos)})')
    plt.xlabel('Eixo X')
    plt.ylabel('Eixo Y')
    plt.grid(True)
    plt.show()

# Cenrios com diferentes quantidades de pontos
print('Plotando 100 pontos...')
gerar_e_plotar_pontos(100)

print('Plotando 1000 pontos...')
gerar_e_plotar_pontos(1000)

print('Plotando 5000 pontos...')
gerar_e_plotar_pontos(5000)

print('Plotando 10000 pontos...')
gerar_e_plotar_pontos(10000)