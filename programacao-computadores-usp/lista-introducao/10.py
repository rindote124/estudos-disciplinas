import numpy as np 

a = np.random.rand(3)
b = np.random.rand(3)

produto_escalar = a @ b
magnitude_a = np.linalg.norm(a)   # conhecido como norma tmb
magnitude_b = np.linalg.norm(b)

cos_theta = produto_escalar / (magnitude_a * magnitude_b)

theta_radianos = np.arccos(cos_theta)

print(theta_radianos)


# produto_escalar = a @ b 
# norma de um vetor = (a @ a)**0.5   raiz quadrada do produto escalar ou tmb, np.sqrt(a @ a)