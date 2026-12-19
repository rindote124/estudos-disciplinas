import numpy as np
import matplotlib.pyplot as plt

v0 = float(input('Digite a velocidade inicial: '))
gravidade = 10

#loop pra montar a lista de ang 
angulos_graus = []
print("Digite os ângulos de lançamento, um por vez. Digite 'stop' para parar.")
while True:
    entrada = input('Ângulo (graus): ')
    if entrada.lower() == "stop":
        break
    try:
        angulo = float(entrada)
        angulos_graus.append(angulo)
    except ValueError:
        print("Entrada inválida. Por favor, digite um número ou 'stop'.")

plt.xlabel("Distância (m)")
plt.ylabel("Altura (m)")
plt.title("Trajetórias da Bala de Canhão")
plt.grid(True)

#loop pra calcula e plota tragetoria
for angulo in angulos_graus:
    #converter o ang pra radianos
    ang_radianos = np.deg2rad(angulo)

    tempo_total = (2 * v0 * np.sin(ang_radianos)) / gravidade

    tempo = np.linspace(0, tempo_total, 100)

    x = v0 * np.cos(ang_radianos) * tempo
    y = v0 * np.sin(ang_radianos) * tempo - 0.5 * gravidade * tempo**2

    plt.plot(x, y, label=f'{angulo} graus')

plt.legend()
plt.show()