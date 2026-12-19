from math import pi 
import pandas as pd # tabela de result
import numpy as np 
import matplotlib.pyplot as plt 

def calcular_pi_monte_carlo(N):
    x = np.random.random(N) # usa random random pq o random.randint gera 0 e 1, o random random gera entre 0 e 1 podendo ser flutuante, 0.532, 0.213, etc, q nesse caso seria mais interessante
    y = np.random.random(N) 
    d_quadrado = x**2 + y**2
    pontos_dentro =  np.sum(d_quadrado <= 1)
    pi_mc = 4 * ( pontos_dentro / N )
    return pi_mc

M = 10
N_values = [10**2, 10**3, 10**4, 10**5, 10**6, 10**7]
resultados_finais = []

for N in N_values:
    resultados_pi = []
    for i in range(M):
        resultado = calcular_pi_monte_carlo(N)
        resultados_pi.append(resultado)

    media_pi = np.mean(resultados_pi)
    desvio_padrao = np.std(resultados_pi) 
    erro_absoluto = abs(pi - media_pi)
    resultados_finais.append({
          'N' : N, 
          'media_pi' : media_pi,
          'desvio_padrao' : desvio_padrao,
          'erro' : erro_absoluto
    })

df_resultados = pd.DataFrame(resultados_finais)
print(df_resultados)

plt.figure(figsize=(8, 6))
plt.plot(df_resultados['N'], df_resultados['erro'], marker = 'o', linestyle = '-', label = 'erro monte carlo')
plt.xscale('log')
plt.yscale('log') # nao tem diferenca entre usar plt.loglog, ou configurar a escala de cada eixo manualmente assim 
plt.xlabel('numero de realizacoes (N)')
plt.ylabel('|$\\pi$ - $\\pi_{MC}$|')
plt.title('erro do metodo de monte carlo para  $\\pi$ em escala log log')
plt.legend()
plt.grid(True, which='both', ls='--')
plt.show()