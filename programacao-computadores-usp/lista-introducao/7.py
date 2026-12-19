import random
import math 

pontos = 10 
pontos_dentro = 0 
pontos_fora = 0

for i in range(pontos):
    x = random.uniform(-1,1)
    y = random.uniform(-1,1)
    z = random.uniform(-1,1)
    d = math.sqrt((x - 0.25)**2 + (y - 0.5)**2 + (z - 0.75)**2)
    if d < 1:
        pontos_dentro += 1
    else:
        pontos_fora += 1
print(pontos_dentro, pontos_fora)