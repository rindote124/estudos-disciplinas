# fzr os graficos do codigo do ultimo exercicio, segue ultimo codigo 
import numpy as np
import matplotlib.pyplot as plt 

# gerar a sequencia
x = [0.1]
a = 1
for i in range(5000):
    x_equacao = a * x[-1] * (1 - x[-1])
    x.append(x_equacao)

# calcular media manual
media_manual = sum(x) / len(x)

# calcular variancia manual
soma_dos_quadrados = 0
for valor_x in x:
    conta = (valor_x - media_manual)**2 
    soma_dos_quadrados += conta
variancia_manual = soma_dos_quadrados / (len(x) - 1)

# calcular media e variancia com numpy
media_numpy = np.mean(x)
variancia_numpy = np.var(x, ddof=1)


print(f"Média manual: {media_manual}")
print(f"Variância manual: {variancia_manual}")
print("---------------------")
print(f"Média com numpy: {media_numpy}")
print(f"Variância com numpy: {variancia_numpy}")

# -------------------------------------------------------------------- # 

#plotagem para diferentes valores de a
a_2 = [1, 2, 3.2, 3.5, 4]
for k in range(len(a_2)):
    x_2 = [0.1]
    for z in range(5000):
        a_2[k]
        x_equacao2 = a_2[k] * x_2[-1] * (1 - x_2[-1])
        x_2.append(x_equacao2)
    plt.scatter(range(5001), x_2, label=f'a={a_2[k]}') 


plt.title('Comportamento do Mapeamento Logístico para Diferentes Valores de a')
plt.xlabel('Passo da Iteração (n)')
plt.ylabel('Valor de x_n')
plt.grid(True)
plt.legend()
plt.show()