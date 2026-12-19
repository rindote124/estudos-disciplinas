import random 
import math 
import numpy as np 

def ponto_distancia_esfera(pontos_total):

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
    return pontos_dentro, pontos_fora

def media_vet_randomico(valor_vet):
    vet_randomico = np.random.rand(valor_vet)  # se eu quisesse, q essa funcao, fosse para varios valores, assim como seu codigo originial, ai eu coloco ali, na 1 primeira linha : N = valor_vet, e coloco um (N[i]) ali no lugar do valor_vet do np.random
    return np.mean(vet_randomico)

def matriz_randomica(valores_linhas_colunas):
    matriz = np.random.rand(valores_linhas_colunas, valores_linhas_colunas)
    return np.mean(matriz)

def prod_escalar_ang(prod_ang, prod_ang2):
    a = prod_ang
    b = prod_ang2

    produto_escalar = a @ b 
    magnitude_a = np.linalg.norm(a)
    magnitude_b = np.linalg.norm(b)

    cos_theta = produto_escalar / (magnitude_a * magnitude_b)
    theta_radianos = np.arccos(cos_theta)
    return theta_radianos

def produto_vetorial(vet1, vet2):
    return np.cross(vet1,vet2)  