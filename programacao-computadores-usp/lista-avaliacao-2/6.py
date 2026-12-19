import numpy as np 
import random 
import pandas as pd
import matplotlib.pyplot as plt 

np.random.uniform

def estimar_pi_3d(N_total):
    N_in = 0
    for i in range(N_total):
        x = random.uniform(1, -1)
        y = random.uniform(1, -1)
        z = random.uniform(1, -1)
        condicao = x**2 + y**2 + z**2 <= 1
        if (x**2 + y**2 + z**2) <=1:
            N_in += 1 
    
    pi_estimado = 6 * ( N_in / N_total )
    return pi_estimado

N_values = [10**2, 10**3, 10**4, 10**5, 10**6]
resultados_pi = []
erros_relativos = []

pi_real = np.pi 

for N in N_values: 
    pi_est = estimar_pi_3d(N)
    resultados_pi.append(pi_est)
    erro_rel = np.abs((pi_est - pi_real) / pi_real)
    erros_relativos.append(erro_rel)

df = pd.DataFrame({
    'N (Pontos)': N_values,
    'pi estimado': resultados_pi,
    'erro relativo': erros_relativos
})

df_styled = df.style.format({
    'N (pontos)': '{:,.0f}'.format, #numero de casas decimais
    'pi estimado': '{:.8f}'.format,
    'erro relativo': '{:.4f}'.format
})

print('tabela de resultados (monte carlo 3d )')
print(df_styled.to_string())

N_plot = 10000
vet_x = np.random.uniform(-1,1, N_plot)
vet_y = np.random.uniform(-1,1, N_plot)
vet_z = np.random.uniform(-1,1, N_plot)
distancia_sqrt = vet_x**2 + vet_y**2 + vet_z**2 
is_inside =  distancia_sqrt <= 1
N_dentro = np.sum(is_inside)

X_dentro = vet_x[is_inside]
Y_dentro = vet_y[is_inside]
Z_dentro = vet_z[is_inside]

is_outside = distancia_sqrt > 1
N_fora = np.sum(is_outside)

X_fora = vet_x[is_outside]
Y_fora = vet_y[is_outside]
Z_fora = vet_z[is_outside]

fig =  plt.figure(figsize=(10, 8))
ax = fig.add_subplot(111, projection='3d') # fig.add_subplot(111) é a forma padrao pra grafico 3d, o 111 significa, linha coluna e grafico

ax.scatter(X_dentro, Y_dentro, Z_dentro, c='blue', marker='o', s=10, label='Dentro da esfera') # marker = estilo da bolinha

ax.scatter(X_fora, Y_fora, Z_fora, c='red', marker='x', s=5, alpha=0.1, label='fora da esfera')

ax.set_xlabel('eixo x')
ax.set_ylabel('eixo y')
ax.set_zlabel('eixo z')
ax.set_title(f'simulacao de monte carlo 3d ({N_plot} pontos)')
ax.set_xlim([-1, 1])
ax.set_ylim([-1, 1])
ax.set_zlim([-1, 1])
ax.legend()

plt.show()