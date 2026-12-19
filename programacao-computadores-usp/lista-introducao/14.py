import numpy as np 
import matplotlib.pyplot as plt

x = np.linspace(1, 4, 100)
m = 50
y = x ** m

plt.plot(x,y) # coloca os eixos  
plt.title(f'grafico da funcao f(x) = x^10') # titulo
plt.xlabel('x') # nome do eixo x 
plt.ylabel('y')  # nome do eixo y 
plt.grid(True)   
plt.show()   #mostrar o grafico  


plt.loglog(x,y)
plt.title(f'grafico da funcao f(x) = x^10 (escala log-log)')
plt.xlabel('x (log scale)')
plt.ylabel('y (log scale)')
plt.grid(True)
plt.show()