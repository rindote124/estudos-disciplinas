import random 
import math
pontos = 10 
pontos_fora = 0 
pontos_dentro = 0 

for i in range(pontos):
    x = random.uniform(-1 ,1)
    y = random.uniform(-1, 1)
    d = math.sqrt(x**2 + y**2)
    if d < 1:
        pontos_dentro += 1 
    else:
        pontos_fora += 1

print(pontos, pontos_fora, pontos_dentro)