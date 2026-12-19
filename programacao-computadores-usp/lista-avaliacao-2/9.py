import numpy as np 
import matplotlib.pyplot as plt 

def caminhar_2d(N):
    x = np.zeros(N + 1)
    y = np.zeros(N + 1)
    d_x = np.array([1, -1, 0, 0]) 
    d_y = np.array([0, 0, 1, -1]) 

    for i in range(N):
        passo = np.random.randint(4)
        x[i + 1] = x[i] + d_x[passo]
        y[i + 1] = y[i] + d_y[passo]
    return x, y

N_values = [10**3, 10**4, 10**5, 10**6]

fig, axs = plt.subplots(2,2, figsize=(12, 8))
fig.suptitle('caminhadas aleatorias 2d com diferentes numeros de passos(N)', fontsize=16)

for i, N in enumerate(N_values):
    row = i // 2 # linha e coluna na hr de plotar
    col = i % 2 

    x_caminhada, y_caminhada = caminhar_2d(N)

    axs[row, col].plot(x_caminhada, y_caminhada, linewidth=0.5) 
    
    axs[row, col].plot(0,0, 'go', markersize=7, label='inicio (0,0)') # tamanho texto  
    axs[row, col].plot(x_caminhada[-1], y_caminhada[-1], 'ro', markersize=7, label='fim') #ultimo elemento

    axs[row, col].set_title(f'$N = 10^{int(np.log10(N))}$ passos', fontsize=14) 
    axs[row, col].set_aspect('equal', adjustable='box') 
    axs[row, col].set_xlabel('posicao x')
    axs[row, col].set_ylabel('posicao y')
    axs[row, col].grid(True, alpha=0.5)
    axs[row, col].legend()

plt.tight_layout(rect=[0, 0.03, 1, 0.97]) # espacamento do sub.plot /layout
plt.show()

def calcular_dm2_t(M,N):
    r_2_caminhadas = np.zeros((M, N + 1)) 

    for i in range(M):
        x_caminhada, y_caminhada = caminhar_2d(N)
        r2_i = x_caminhada**2 + y_caminhada**2 #distancia quadratica 
        r_2_caminhadas[i, :] = r2_i 

    dm2_t = np.mean(r_2_caminhadas, axis=0 ) #horizontal, vertical
    return dm2_t

def caminhar_3d(N):
    x = np.zeros(N+1)
    y = np.zeros(N+1)
    z = np.zeros(N+1) 
    d_x = np.array([1, -1, 0, 0, 0, 0])
    d_y = np.array([0, 0, 1, -1, 0, 0])
    d_z = np.array([0, 0, 0, 0, 1, -1])
    for i in range(N):
        passo = np.random.randint(6)
        x[i + 1] = x[i] + d_x[passo]
        y[i + 1] = y[i] + d_y[passo]
        z[i + 1] = z[i] + d_z[passo]
    return x, y, z # n tem problema msm nomes nas 2 funcao, na hr de chamar vc vai definir um nome pra variavel q vai carregar o valor, e ai ss importa e vc poe difernete


def calcular_dm3_t(M,N): #distancia quadratica media 
    r_3_caminhadas = np.zeros((M, N + 1))

    for i in range(M):
        x_caminhada, y_caminhada, z_caminhada = caminhar_3d(N)
        r3_i = x_caminhada**2 + y_caminhada**2 + z_caminhada**2
        r_3_caminhadas[i, :] = r3_i

    dm3_t = np.mean(r_3_caminhadas, axis=0)
    return dm3_t


M_realizacoes = 1000
N_passos = 10**4 

dm2_t = calcular_dm2_t(M_realizacoes, N_passos)
dm3_t = calcular_dm3_t(M_realizacoes, N_passos)

t_steps = np.arange(N_passos + 1)

plt.figure(figsize=(10, 6))
plt.plot(t_steps, dm2_t, label=f'media 2d de M={M_realizacoes} caminhadas')
plt.plot(t_steps, dm3_t, label=f'media 3d de M={M_realizacoes} caminhadas')
plt.plot(t_steps, t_steps, 'k--', label='$d_m^2(t) = t$ (teorico)', alpha=0.7)

plt.title('distancia quadratica media $d_m^2(t)$ vs. numero de passos $t$', fontsize=15)
plt.xlabel('numero de passos')
plt.ylabel('distancia quadratica media')
plt.grid(True, alpha=0.5)
plt.legend()
plt.show()


N_3d = 10**4 

x_3d, y_3d, z_3d = caminhar_3d(N_3d)

fig_3d = plt.figure(figsize=(8, 8))
ax_3d = fig_3d.add_subplot(111, projection='3d')

ax_3d.plot(x_3d, y_3d, z_3d, linewidth=0.5, label=f'caminhada 3d (N={N_3d})')
ax_3d.scatter(0, 0, 0, color='green', marker='o', s=50, label='inicio (0,0,0)')
ax_3d.scatter(x_3d[-1], y_3d[-1], z_3d[-1], color='red', marker='o', s=50, label='fim')

ax_3d.set_title(f'caminhada aleatoria 3d com N={N_3d} passos', fontsize=15)
ax_3d.set_xlabel('posicao x')
ax_3d.set_ylabel('posicao y')
ax_3d.set_zlabel('posicao z')
ax_3d.legend()
plt.show()