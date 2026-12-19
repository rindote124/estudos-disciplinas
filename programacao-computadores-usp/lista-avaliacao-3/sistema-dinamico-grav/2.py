import numpy as np
import os

#funcao que salve o historico em um arquivo de texto 

def aceleracao_gravitacional(r1, r2, m1, m2, gamma):
    r_vec = r1 - r2
    r_mag = np.linalg.norm(r_vec)
    r_mag_cubed = r_mag**3  

    if r_mag == 0:
        return np.array([0.0, 0.0]), np.array([0.0, 0.0])

    a1 = - (gamma * m2 / r_mag_cubed) * r_vec
    a2 = - (gamma * m1 / r_mag_cubed) * (-r_vec) 
    
    return a1, a2


def verlet_velocidade_e_salvar(r1_0, v1_0, r2_0, v2_0, m1, m2, gamma, dt, N_steps, filename="evol.txt"):
    r1_n = np.array(r1_0, dtype=float)
    v1_n = np.array(v1_0, dtype=float)
    r2_n = np.array(r2_0, dtype=float)
    v2_n = np.array(v2_0, dtype=float)
    tn = 0.0 
    n = 0    

    try:
        evolfile = open(filename, 'w')
    except Exception as e:
        print(f"Erro ao abrir o arquivo {filename}: {e}")
        return None

    formato = "%f %f %f %f %f %f %f %f %f\n"

    a1_n, a2_n = aceleracao_gravitacional(r1_n, r2_n, m1, m2, gamma)

    while n <= N_steps:
        
        linha_dados = formato % (
            tn, 
            r1_n[0], r1_n[1], v1_n[0], v1_n[1],    #formatando linha de dados 
            r2_n[0], r2_n[1], v2_n[0], v2_n[1]  
        )
        evolfile.write(linha_dados)
        
        if n == N_steps:
            break
            
        r1_n_mais_1 = r1_n + v1_n * dt + 0.5 * a1_n * dt**2
        r2_n_mais_1 = r2_n + v2_n * dt + 0.5 * a2_n * dt**2

        a1_n_mais_1, a2_n_mais_1 = aceleracao_gravitacional(r1_n_mais_1, r2_n_mais_1, m1, m2, gamma)

        v1_n_mais_1 = v1_n + 0.5 * (a1_n + a1_n_mais_1) * dt
        v2_n_mais_1 = v2_n + 0.5 * (a2_n + a2_n_mais_1) * dt
        
        tn = tn + dt
        
        n = n + 1
        
        r1_n, v1_n = r1_n_mais_1, v1_n_mais_1
        r2_n, v2_n = r2_n_mais_1, v2_n_mais_1
        a1_n, a2_n = a1_n_mais_1, a2_n_mais_1
        
    evolfile.close()
    
    return filename

gamma = 1.0
dt = 0.01
m1 = 1.0
m2 = 1.0 
N_steps = 2000
arquivo_saida = "evolucao_verlet.txt"

r1_0 = [0.0, 0.0]   # posicoes iniciais 
v1_0 = [0.0, 0.0]

r2_0 = [1.0, 0.0]
v2_0 = [0.0, 1.0]

print(f" Iniciando simulação e salvamento em {arquivo_saida}...")
nome_arquivo_salvo = verlet_velocidade_e_salvar(
    r1_0, v1_0, r2_0, v2_0, m1, m2, gamma, dt, N_steps, arquivo_saida
)


if nome_arquivo_salvo and os.path.exists(nome_arquivo_salvo):
    print(f" Simulação concluída. Dados salvos em '{nome_arquivo_salvo}'.")
    
   
    print("\nConteúdo das primeiras 5 linhas do arquivo:")
    with open(nome_arquivo_salvo, 'r') as f:
        linhas = [next(f) for _ in range(5)]
        print("Tempo | R1x | R1y | V1x | V1y | R2x | R2y | V2x | V2y")
        print("-" * 65)
        for linha in linhas:
            print(linha.strip())
else:
    print(" Falha na simulação ou no salvamento do arquivo.")