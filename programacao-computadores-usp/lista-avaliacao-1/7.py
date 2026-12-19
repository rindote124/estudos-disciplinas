import numpy as np
import matplotlib.pyplot as plt

# gerar lista valores de a
a_values = np.linspace(1, 4, 1000)

plt.figure(figsize=(10, 6))

# loop pra cada valor de a
for a in a_values:
    # reiniciar sequencia para cada a
    x = [0.1]
    
    #rodar simulacao pra 6000
    for _ in range(6000):
        x_equacao = a * x[-1] * (1 - x[-1])
        x.append(x_equacao)

    valores_estaveis = x[5000:]
    
    plt.plot([a] * len(valores_estaveis), valores_estaveis, ',k', alpha=0.2)

plt.title('Diagrama de Bifurcação do Mapeamento Logístico')
plt.xlabel('Valor de a')
plt.ylabel('Valores de x em longo prazo')
plt.show()