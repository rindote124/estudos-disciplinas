import numpy as np 


def detecta_sequencia(N, n):
    lancamentos = np.random.randint(0, 2, N)
# cara = 1 e coroa/cruz = 0

    for i in range(N - n + 1):
        sub_sequencia = lancamentos[i : i + n]

        padrao_caras = np.ones(n, dtype=int) # np ones cria um array de numeros 1

        if np.array_equal(sub_sequencia, padrao_caras):
            return 1
    return 0 

N_lancamentos = 10
n1 = 3
M_experimentos = 100000
num_sucessos1 = 0

for i in range(M_experimentos):
    resultado = detecta_sequencia(N_lancamentos, n1)
    num_sucessos1 += resultado 

probabilidade1 = num_sucessos1 / M_experimentos

n2 =  5 
num_sucessos2 = 0

for i in range(M_experimentos):
    resultado = detecta_sequencia(N_lancamentos, n2)
    num_sucessos2 += resultado # pq n 2 resultados diferentes pra calcula a probabilidade?

probabilidade2 = num_sucessos2 / M_experimentos


print(f'simulacao de probabilidade (M = {M_experimentos} experimentos)')
print(f'N lancamentos : {N_lancamentos}')
print('\n')
print(f'para n = {n1} ')
print(f'sucessos : {num_sucessos1}')
print(f'probabilidade : {probabilidade1:.4f}')
print('\n')
print(f'para n = {n2}')
print(f'sucessos : {num_sucessos2}')
print(f'probabiliade = {probabilidade2:.4f}')
