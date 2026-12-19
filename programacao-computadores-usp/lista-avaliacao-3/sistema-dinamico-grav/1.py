import numpy as np

#implementar metodo de verlet e retornar a pocisao dos corpos e a velocidade como funcao do tempo 

def aceleracao_gravitacional(r1, r2, m1, m2, gamma):
    r_vec = r1 - r2
   
    r_mag = np.linalg.norm(r_vec)
    
    r_mag_cubed = r_mag**3  

    if r_mag == 0:
        return np.array([0.0, 0.0]), np.array([0.0, 0.0])

    a1 = - (gamma * m2 / r_mag_cubed) * r_vec
    
    a2 = - (gamma * m1 / r_mag_cubed) * (-r_vec) 
    
    return a1, a2

def verlet_velocidade(r1_0, v1_0, r2_0, v2_0, m1, m2, gamma, dt, N_steps):
    r1_n = np.array(r1_0, dtype=float)   
    v1_n = np.array(v1_0, dtype=float)
    r2_n = np.array(r2_0, dtype=float)
    v2_n = np.array(v2_0, dtype=float)
    
    R1 = np.zeros((N_steps + 1, 2))
    V1 = np.zeros((N_steps + 1, 2))
    R2 = np.zeros((N_steps + 1, 2))
    V2 = np.zeros((N_steps + 1, 2))
    T = np.zeros(N_steps + 1)

    R1[0], V1[0] = r1_n, v1_n   # atribuindo valor
    R2[0], V2[0] = r2_n, v2_n
    T[0] = 0.0

    a1_n, a2_n = aceleracao_gravitacional(r1_n, r2_n, m1, m2, gamma)

    for n in range(N_steps):
        r1_n_mais_1 = r1_n + v1_n * dt + 0.5 * a1_n * dt**2  
        r2_n_mais_1 = r2_n + v2_n * dt + 0.5 * a2_n * dt**2

        a1_n_mais_1, a2_n_mais_1 = aceleracao_gravitacional(r1_n_mais_1, r2_n_mais_1, m1, m2, gamma)

        v1_n_mais_1 = v1_n + 0.5 * (a1_n + a1_n_mais_1) * dt
        v2_n_mais_1 = v2_n + 0.5 * (a2_n + a2_n_mais_1) * dt
        
        t_n_mais_1 = T[n] + dt
        
        R1[n+1], V1[n+1] = r1_n_mais_1, v1_n_mais_1
        R2[n+1], V2[n+1] = r2_n_mais_1, v2_n_mais_1
        T[n+1] = t_n_mais_1

        r1_n, v1_n = r1_n_mais_1, v1_n_mais_1  # atribuindo valor
        r2_n, v2_n = r2_n_mais_1, v2_n_mais_1
        a1_n, a2_n = a1_n_mais_1, a2_n_mais_1 

    return T, R1, V1, R2, V2

gamma = 1.0
dt = 0.01
m1 = 1.0
m2 = 1.0 
N_steps = 2000

r1_0 = [0.0, 0.0]
v1_0 = [0.0, 0.0]

r2_0 = [1.0, 0.0]
v2_0 = [0.0, 1.0]

T, R1, V1, R2, V2 = verlet_velocidade(r1_0, v1_0, r2_0, v2_0, m1, m2, gamma, dt, N_steps)

print("--- Simulação Verlet-Velocidade Concluída ---")
print(f"Tempo total (T_final): {T[-1]:.2f}")
print(f"Dimensões de R1 (Posições Corpo 1): {R1.shape}")
print(f"R1 na posição final: ({R1[-1, 0]:.4f}, {R1[-1, 1]:.4f})")
print(f"R2 na posição final: ({R2[-1, 0]:.4f}, {R2[-1, 1]:.4f})")