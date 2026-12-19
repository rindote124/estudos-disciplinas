import numpy as np 
import time 
import matplotlib.pyplot as plt

# parte 1 vetores
N_vec = [10**4, 10**5, 10**6, 10**7]
tempos1 = []

for n in N_vec:
    a = np.random.rand(n)
    b = np.random.rand(n)
    alpha = np.random.rand()
    beta = np.random.rand()
    t_start = time.time()
    #calculo do vetor c
    c = (alpha * a ) + (beta * b )
    t_stop = time.time()
    tempo = t_stop - t_start 
    tempos1.append(tempo)

# plotagem da parte 1
plt.figure()
plt.plot(N_vec, tempos1)
plt.title('Tempo de Operação com Vetores')
plt.xlabel('Dimensão n')
plt.ylabel('Tempo (s)')
plt.grid(True)
plt.show()

plt.figure()
plt.loglog(N_vec, tempos1)
plt.title('Tempo de Operação com Vetores (LOGLOG)')
plt.xlabel('Dimensão n')
plt.ylabel('Tempo (s)')
plt.grid(True)
plt.show()

# parte 2 matriz randomica e calcular sua m-essima potencia 
n_mat = [500, 1000, 1500]
m_values = [2, 3, 4]
tempos_m2 = []
tempos_m3 = []
tempos_m4 = []

for n in n_mat:
    A = np.random.rand(n, n)

    potencia_atual = A.copy()
    
    # loop para calcular A^m para cada m
    for m in m_values:
        if m > 1:
            # medir o tempo pra multiplicacao
            t_start = time.time()
            potencia_atual = potencia_atual @ A
            t_stop = time.time()
            tempo = t_stop - t_start
        else:
            tempo = 0 
            
        if m == 2:
            tempos_m2.append(tempo)
        elif m == 3:
            tempos_m3.append(tempo)
        elif m == 4:
            tempos_m4.append(tempo)

# plotagem parte 2
plt.figure()
plt.loglog(n_mat, tempos_m2, marker='o', label='m=2')
plt.loglog(n_mat, tempos_m3, marker='s', label='m=3')
plt.loglog(n_mat, tempos_m4, marker='^', label='m=4')
plt.title('Tempo de Cálculo do vetor vs. Dimensão da Matriz (LOGLOG)')
plt.xlabel('Dimensão n')
plt.ylabel('Tempo (s)')
plt.legend()
plt.grid(True)
plt.show()



# pede uma conclusao: em um gráfico loglog, 
# uma inclinação mais acentuada significa que o tempo de cálculo aumenta muito mais rapidamente à medida que n cresce.
#Para a operação com vetores, a inclinação é próxima de 1, indicando uma complexidade de tempo de O(n).
#Para a multiplicação de matrizes, a inclinação é próxima de 3, o que indica uma complexidade de O(n**3)
# O exercício demonstra de forma prática como a notação Big-O se manifesta no desempenho real dos algoritmos.
# cálculo de vetores é um problema linear, enquanto a multiplicação de matrizes é um problema cúbico, muito mais "caro" 
# computacionalmente para grandes dimensões.