import numpy as np
import matplotlib.pyplot as plt 

v0 = float(input('Digite a velocidade inicial: ')) 
ang_lancament_graus = float(input('digite o angulo de lancamento( em graus ):'))
ang_radianos = np.deg2rad(ang_lancament_graus) 
gravidade = 10

tempo_total = (2 * v0 * np.sin(ang_radianos)) / gravidade

tempo = np.linspace(0, tempo_total, 100)


x = v0 * np.cos(ang_radianos) * tempo
y = v0 * np.sin(ang_radianos) * tempo - 0.5 * gravidade * tempo**2

plt.plot(x,y)
plt.xlabel('distancia (m)')
plt.ylabel('altura (m)')
plt.title('trajetoria da bala de canhao')
plt.grid(True)
plt.show()

N = [30, 45, 60]
for i in range(len(N)):
    ang_radianos2 = np.deg2rad(N[i]) 
    x2 = v0 * np.cos(ang_radianos2) * tempo
    y2 = v0 * np.sin(ang_radianos2) * tempo - 0.5 * gravidade * tempo**2
    plt.plot(x2, y2, label=f'{N[i]} graus')
plt.title('trajetoria da bala com diferentes angulos')
plt.xlabel('distancia(m)')
plt.ylabel('distancia(m)')
plt.legend()
plt.show()
