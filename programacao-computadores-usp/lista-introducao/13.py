import numpy as np 
import matplotlib.pyplot as plt
s = np.random.randint(1, 7, size =(100000,10)) # s é o resultado basicamente
somas = np.sum(s, axis=1)

counts, bins = np.histogram(somas, bins=60)
plt.stairs(counts, bins)  # grafico em degrais 
plt.show()