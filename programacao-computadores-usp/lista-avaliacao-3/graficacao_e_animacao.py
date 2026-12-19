import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

#geracao da malha
domain_limit = np.pi
x = np.linspace(-domain_limit, domain_limit, 50)
y = np.linspace(-domain_limit, domain_limit, 50)
X, Y = np.meshgrid(x, y)  #pega 1 ou mais arrays 1d e transforma em duas ou mais matrizes 2d 


#gradiente
F = np.cos(X) * np.cos(Y)

Fx = -np.sin(X) * np.cos(Y)  
Fy = -np.cos(X) * np.sin(Y)  


#plotagem 3d da superficie da funcao 
fig1 = plt.figure(figsize=(10, 8))
ax1 = fig1.add_subplot(111, projection='3d')

surface = ax1.plot_surface(X, Y, F, cmap='viridis', edgecolor='none', alpha=0.9)

ax1.set_title(r'Superfície de $f(x, y) = \cos(x)\cos(y)$')
ax1.set_xlabel('Eixo X')
ax1.set_ylabel('Eixo Y')
ax1.set_zlabel('f(x, y)')
fig1.colorbar(surface, shrink=0.5, aspect=5)
ax1.view_init(elev=30, azim=50) 


#plotagem das curvas de niveis preenchido 
fig2, ax2 = plt.subplots(figsize=(8, 8))

levels = np.linspace(F.min(), F.max(), 25)
contour_fill = ax2.contourf(X, Y, F, levels=levels, cmap='RdYlBu')  #preencher

ax2.set_title(r'Curvas de Nível Preenchidas de $f(x, y)$')
ax2.set_xlabel('X')
ax2.set_ylabel('Y')
ax2.axis('equal') 
fig2.colorbar(contour_fill, label='f(x, y)')


#plotagem do gradiente e das curvas de niveis juntos 
fig3, ax3 = plt.subplots(figsize=(10, 10))

skip = slice(None, None, 4)  #reduzir numero de pontos mantenho estrutura geral dos dados
X_sub = X[skip, skip]
Y_sub = Y[skip, skip]
Fx_sub = Fx[skip, skip]
Fy_sub = Fy[skip, skip]

contour_lines = ax3.contour(X, Y, F, levels=10, colors='black', linestyles='solid', alpha=0.6) #linhas de contorno 
ax3.clabel(contour_lines, inline=True, fontsize=9) #rotulos de texto

ax3.quiver(X_sub, Y_sub, Fx_sub, Fy_sub, color='red', scale=20, scale_units='x', linewidth=0.5)

ax3.set_title(r'Gradiente ($\nabla f$) Ortogonal às Curvas de Nível')
ax3.set_xlabel('X')
ax3.set_ylabel('Y')
ax3.axis('equal')
ax3.grid(True, linestyle=':')

plt.tight_layout()
plt.show()