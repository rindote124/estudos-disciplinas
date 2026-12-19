import numpy as np 

x = [0.1]
a = 1
#media manual
for i in range(5000):
    x_equacao = a * x[-1] * (1 - x[-1])
    x.append(x_equacao)

media_x_manual = sum(x) / len(x)

#variancia manual (dispercao)
soma_dos_quadrados = 0
for j in range(len(x)):
    conta = (x[j] - media_x_manual)**2 
    soma_dos_quadrados += (conta)


variancia_manual = soma_dos_quadrados / (len(x) - 1)

#media e variancia por numpy
media_numpy = np.mean(x)
var_numpy = np.var(x, ddof=1)

print('media manual: ', media_x_manual)
print('variancia manual: ', variancia_manual)
print('---------------------')
print('media por numpy: ', media_numpy)
print('variancia por numpy: ', var_numpy)