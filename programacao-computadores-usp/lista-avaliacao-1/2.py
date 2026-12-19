import numpy as np 
import matplotlib.pyplot as plt 
import time 

#multiploicacao de matriz manual
def multi_matrizes(A, B):
    m, r1 = A.shape
    r2, n = B.shape
    if r1 != r2:
        raise ValueError('as dimensoes das matrizes nao sao compativeis para multiplicacao')
    C = np.zeros((m,n))
    for i in range(m):
        for j in range(n):
            for k in range(r1):
                C[i, j] += A[i, k] * B[k,j]
    return C 

#mult de matriz por numpy
def multi_rapida(A, B): 
   t_start = time.time()
   C = A @ B 
   t_end = time.time()
   return t_end - t_start 

dimensions = [50, 100, 150, 200, 250]
manual_times = []
numpy_times = []

for n in dimensions:
    print(f'testando com dimensao {n}x{n}...')
    A = np.random.rand(n, n)
    B = np.random.rand(n, n)

    t_start = time.time()
    _ = multi_matrizes(A, B)
    t_end = time.time()
    manual_time = t_end - t_start
    manual_times.append(manual_time)

    numpy_time = multi_rapida(A, B)
    numpy_times.append(numpy_time)

#plotagem do grafic
plt.figure(figsize=(10,6))
plt.loglog(dimensions, manual_times, 'o-', label='implementacao manual (For loops)')
plt.loglog(dimensions, numpy_times, 'o-', label='metodo numpy (@)')
plt.xlabel('dimensao da matriz (n)', fontsize = 12)
plt.ylabel('tempo de calculo (s)', fontsize = 12)
plt.title('comparacao 2 formas de multiplicacao de matrizes', fontsize = 14)
plt.legend()
plt.grid(True, which="both", ls="--")
plt.show()