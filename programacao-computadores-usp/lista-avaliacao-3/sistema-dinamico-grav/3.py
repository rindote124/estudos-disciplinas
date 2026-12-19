import numpy as np
import matplotlib.pyplot as plt
import os

#funcao que carregue o arquivo do exercicio anterior 

def aceleracao_gravitacional(r1, r2, m1, m2, gamma):
    r_vec = r1 - r2
    r_mag = np.linalg.norm(r_vec)
    r_mag_cubed = r_mag**3  

    if r_mag == 0:
        return np.array([0.0, 0.0]), np.array([0.0, 0.0])

    a1 = - (gamma * m2 / r_mag_cubed) * r_vec
    a2 = - (gamma * m1 / r_mag_cubed) * (-r_vec) 
    
    return a1, a2

def calcular_energia_cinetica(V1, V2, m1, m2):
    norm_v1_squared = np.sum(V1**2, axis=1) #horizontal 
    norm_v2_squared = np.sum(V2**2, axis=1)
    
    K = 0.5 * m1 * norm_v1_squared + 0.5 * m2 * norm_v2_squared
    return K

def verlet_velocidade_e_salvar(r1_0, v1_0, r2_0, v2_0, m1, m2, gamma, dt, N_steps, filename):
    r1_n = np.array(r1_0, dtype=float)
    v1_n = np.array(v1_0, dtype=float)
    r2_n = np.array(r2_0, dtype=float)
    v2_n = np.array(v2_0, dtype=float)
    tn = 0.0
    n = 0
    
    try:
        evolfile = open(filename, 'w')  # cria arquivo ( w )
    except Exception as e:
        print(f"Erro ao abrir o arquivo {filename}: {e}")
        return None

    formato = "%f %f %f %f %f %f %f %f %f\n"  # formatacao dos dados de ponto flutuante

    a1_n, a2_n = aceleracao_gravitacional(r1_n, r2_n, m1, m2, gamma)

    while n <= N_steps:
        
        linha_dados = formato % (
            tn, 
            r1_n[0], r1_n[1], v1_n[0], v1_n[1],
            r2_n[0], r2_n[1], v2_n[0], v2_n[1]
        )
        evolfile.write(linha_dados)  # escreve os dados do arquivo 
        
        if n == N_steps:
            break
            
        r1_n_mais_1 = r1_n + v1_n * dt + 0.5 * a1_n * dt**2
        r2_n_mais_1 = r2_n + v2_n * dt + 0.5 * a2_n * dt**2

        a1_n_mais_1, a2_n_mais_1 = aceleracao_gravitacional(r1_n_mais_1, r2_n_mais_1, m1, m2, gamma)

        v1_n_mais_1 = v1_n + 0.5 * (a1_n + a1_n_mais_1) * dt
        v2_n_mais_1 = v2_n + 0.5 * (a2_n + a2_n_mais_1) * dt
        
        r1_n, v1_n = r1_n_mais_1, v1_n_mais_1
        r2_n, v2_n = r2_n_mais_1, v2_n_mais_1
        a1_n, a2_n = a1_n_mais_1, a2_n_mais_1
        tn = tn + dt
        n = n + 1
        
    evolfile.close()
    return filename

def carregar_e_plotar(filename, m1, m2, ax_trajetoria, ax_energia, label):
    try:
        data = np.loadtxt(filename) #ler dados do arquivo
    except FileNotFoundError:
        print(f" Erro: Arquivo '{filename}' não encontrado.")
        return
    
    T = data[:, 0]
    R1 = data[:, 1:3] 
    R2 = data[:, 5:7] 
    V1 = data[:, 3:5] 
    V2 = data[:, 7:9]

    K_t = calcular_energia_cinetica(V1, V2, m1, m2)

    ax_trajetoria.plot(R1[:, 0], R1[:, 1], linestyle='-', label=f'Corpo 1 ({label})')
    ax_trajetoria.plot(R2[:, 0], R2[:, 1], linestyle='--', label=f'Corpo 2 ({label})')
    
    ax_energia.plot(T, K_t, label=label)

gamma = 1.0
dt = 0.01
m1 = 1.0
N_steps = 2000


r1_0 = [0.0, 0.0]
v1_0 = [0.0, 0.0]
r2_0 = [1.0, 0.0]
v2_0 = [0.0, 1.0]


massas_m2 = [0.001, 0.01, 0.1, 1.0, 2.0]


fig, (ax_trajetoria, ax_energia) = plt.subplots(1, 2, figsize=(15, 6))

print("Iniciando simulações para diferentes m2...")

for m2_val in massas_m2:
    label_m2 = f'$m_2={m2_val}$'
    filename = f"evolucao_m2_{m2_val}.txt"
    
    print(f" -> Rodando simulação para {label_m2} e salvando em {filename}...")
    verlet_velocidade_e_salvar(r1_0, v1_0, r2_0, v2_0, m1, m2_val, gamma, dt, N_steps, filename)
    
    print(f" -> Carregando e plotando resultados para {label_m2}...")
    carregar_e_plotar(filename, m1, m2_val, ax_trajetoria, ax_energia, label_m2)

ax_trajetoria.set_xlabel('Posição X')
ax_trajetoria.set_ylabel('Posição Y')
ax_trajetoria.set_title(f'Trajetórias (m1={m1}) para diferentes $m_2$')
ax_trajetoria.set_aspect('equal', adjustable='box') 
ax_trajetoria.grid(True, linestyle=':', alpha=0.6)
ax_trajetoria.legend(title='Corpo e Massa', fontsize='small')

ax_energia.set_xlabel('Tempo ($t$)')
ax_energia.set_ylabel(r'Energia Cinética Total ($\mathcal{K}(t)$)')
ax_energia.set_title('Energia Cinética Total vs. Tempo')
ax_energia.grid(True, linestyle=':', alpha=0.6)
ax_energia.legend(title='Massa do Corpo 2', fontsize='small')

plt.tight_layout()
plt.show()

print("\nSimulações e plotagens comparativas concluídas.")
