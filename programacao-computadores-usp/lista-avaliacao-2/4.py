import numpy as np 
import matplotlib.pyplot as plt 


def f(x):
    return 1 + 1/2 * (np.sin(2*x))**3 # pq return aq

def g(x):
    return 3 + 1/2 * (np.cos(3*x))**5

X= np.linspace(0, 2*np.pi, 1000) #cria um array, de valores espacados, comeco fim e quantidade

Yf = f(X)
Yg = g(X)

plt.figure(figsize=(10, 6))
plt.plot(X, Yf, label='f(x) = 1 + 1/2 * sin³(2x)', color = 'blue')
plt.plot(X, Yg, label='g(x) = 3 + 1/2 * cos⁵(3x)', color = 'red')
plt.xlabel("eixo x (Intervalo [0, 2π])")
plt.ylabel('eixo y')
plt.title('Gráfico das Funções no Intervalo [0, 2π]')
plt.grid(True)
plt.show()

N = 50000
valx = np.random.uniform(0, 2*np.pi, N) #retorna uma array de numeros float, min max e tamanho
valy = np.random.uniform(0.5, 3.5, N)

area_tri = 6 * np.pi
condicao = (valy > f(valx)) & (valy < g(valx))
N_dentro = np.sum(condicao) # a linha de cima, com menor maior, transofrma as coisa em booleano, true e falso, e o np.sum trata true e falso como 1 e 0, fznd a checagem de quantos true tem
MC = area_tri  * (N_dentro / N)

area_analitica = 4 * np.pi

print(f'calculo da area ')
print(f"Área Analítica (Exata): {area_analitica:.4f}")
print(f"Área por Monte Carlo (N={N}): {MC:.4f}")
print(f"Diferença Percentual: {abs(MC - area_analitica) / area_analitica * 100:.2f}%") # oq é esse abs


X_dentro = valx[condicao]
Y_dentro = valy[condicao]
X_fora = valx[~condicao] # O operador ~ inverte a condição (os que caíram fora)
Y_fora = valy[~condicao]

X_linha = np.linspace(0, 2 * np.pi, 1000) #comeco fim e quantidade
plt.figure(figsize = (10, 6))
plt.plot(X_linha, f(X_linha), color='blue', label='f(x) (limite inferior)')
plt.plot(X_linha, g(X_linha), color='red', label ='g(x) (limite superior)')

plt.scatter(X_fora, Y_fora, color='lightgray', s=1, alpha=0.2, label = 'pontos fora')
plt.scatter(X_dentro, Y_dentro, color='green', s=1, alpha=0.6, label='Pontos Dentro')

plt.title(f'metodo monte carlo para area')
plt.xlabel('x')
plt.ylabel('y')
plt.legend()
plt.grid(True)
plt.show()
