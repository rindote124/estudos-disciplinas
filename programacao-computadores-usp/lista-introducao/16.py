import numpy as np 
import matplotlib.pyplot as plt 

x = np.random.uniform(0, 2, 100)
y = np.random.uniform(-2, 1, 100)

plt.scatter(x,y)
plt.title('pontos aleatorios no plano [o, 2] x [-2, 1]')
plt.xlabel('x')
plt.ylabel('y')

plt.show()