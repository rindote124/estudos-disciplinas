import numpy as np 
import matplotlib.pyplot as plt

x = np.linspace(0, 2*np.pi)
m = 15
y = np.sin (m * x)

plt.plot(x,y)
plt.title('grafico da funcao')
plt.xlabel('x')
plt.ylabel('y')
plt.grid(True)
plt.show()
