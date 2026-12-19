import numpy as np 
import matplotlib.pyplot as plt 


def serie_leibniz(N):
    soma = 0
    denominador = 1
    sinal = 1
    for i in range(N):
        termo = sinal / denominador 
        soma = soma + termo 
        sinal = sinal * -1
        denominador = denominador + 2
    return soma * 4


erros = []
valores_DEn = []
for N in range(1, 1001):
    erro = np.pi - serie_leibniz(N)
    erros.append(erro)
    valores_DEn.append(N)


plt.plot(valores_DEn, erros)
plt.title('erro da aproximacao de pi por serie de leibniz')
plt.xlabel('x (N)')
plt.ylabel('y (Erro)')
plt.grid(True)
plt.show()


plt.loglog(valores_DEn, erros)
plt.title('erro da aproximacao de pi por serie de leibniz(LOGLOG)')
plt.xlabel('x (N)')
plt.ylabel('y (Erro)')
plt.grid(True)
plt.show()