import numpy as np 
import matplotlib.pyplot as plt 

num_pontos = 1000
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

#plotagem grafic
plt.figure(figsize=(6, 6))
plt.scatter(x_pontos_validos, y_pontos_validos, s=5)
plt.title('pontos aleatorios no triangulo')
plt.xlabel('eixo x')
plt.ylabel('eixo y')
plt.grid(True)
plt.show()