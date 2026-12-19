import numpy as np 
import matplotlib.pyplot as plt 
import pandas as pd 

def calcular_pi_rieman(N):
    
    delta_x = 1 / N 
    indices_i = np.arange(1, N+1) #arange cria uma array espacada uniformemente dentro de um dado intervalo
    x_i = indices_i * delta_x

    f_xi = np.sqrt(1-x_i**2)
    
    
    soma_f_xi = np.sum(f_xi)
    s_r = delta_x * soma_f_xi

    pi_rieman = s_r * 4
    return pi_rieman

N_values = [10, 100, 1000, 10000]
pi_real = np.pi 
pi_calculados = []
erros = []


for N in N_values: 
    pi_calculado = calcular_pi_rieman(N)
    erro = np.abs(pi_real - pi_calculado) # np.abs = funcao numpy para numero absoluto ( | x | )
    pi_calculados.append(pi_calculado)
    erros.append(erro)
    print(f'N{N:<6} | pi calculado: {pi_calculado:.8f} | erro : {erro:.2e}') # o do N é, alinhado para esquerda, e no min 6 casas, o pi é 8 casas decimais, e o erro é 2 casas apos o .

plt.figure(figsize=(8,6))
plt.loglog(N_values, erros)
plt.xlabel('valores de N ')
plt.ylabel('erro')
plt.title('pi por raimen')
plt.grid(True)
plt.show()


dados = {
    'N': N_values,
    'pi_calculado' : pi_calculados,
    'erro' : erros
}

tabela_resultados = pd.DataFrame(dados)
tabela_formatada = tabela_resultados.style.format({
    'pi_calculado' : '{:.13f}', # pi cm mais casas 
    'erro': '{:.2e}' # erro em notacao cientifica
})
print(tabela_formatada.to_string()) # ao usar .style e .format, vc altera as configuracoes do data frame, ai o to string volta para padrao para poder ser impresso