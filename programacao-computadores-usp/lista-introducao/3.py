import numpy as np
soma = 0
denominador = 1
sinal = 1

for i in range(50):  #quanto mais numeros colocar aq, mais proximo de pi 
    termo = sinal / denominador 
    soma = soma + termo 
    sinal = sinal * -1
    denominador = denominador + 2 
print(soma * 4)

print(np.pi)