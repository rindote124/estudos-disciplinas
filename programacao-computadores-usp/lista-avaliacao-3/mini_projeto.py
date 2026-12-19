import numpy as np
import matplotlib.pyplot as plt

def calcular_massas(N, L=1.0):
    Delta_x = L / N
    x = np.linspace(Delta_x, L, N) 
    massas_rho1 = np.full(N, 1.0 * Delta_x) 
    rho2_func = lambda x_val: 0.5 * (1 + np.exp(-100 * (x_val - 0.5)**2))
    massas_rho2 = rho2_func(x) * Delta_x
    
    return massas_rho1, massas_rho2

def calcular_propriedades_flutuacao(N, L=1.0, rho_barra=900.0, rho_f=1000.0): # massa, vol, e empuxo
    Delta_x = L / N
    x = np.linspace(Delta_x, L, N)

    phi_func = lambda x_val: 2.0 * (1 + np.exp(-200 * (x_val - 0.5)**2))
    
    area_func = lambda x_val: np.pi * (phi_func(x_val)**2) / 4.0
    
    volumes = area_func(x) * Delta_x
    
    massas = volumes * rho_barra
    
    g = 9.8
    forca_empuxo_abs = rho_f * volumes * g
    
    forcas_externas = -forca_empuxo_abs 
    
    return massas, forcas_externas

def resolver_equilibrio_iterativo(massas, sigma=2.0, L=1.0, g=9.8, 
                                 max_iter=5000, tol=1e-6, metodo='Jacobi',
                                 forcas_externas=None):

    N = len(massas) 
    Delta_x = L / N
    
    y = np.zeros(N + 2) 
    
    if forcas_externas is None:
        forcas_externas = np.zeros(N)
    
    m = massas
    f = forcas_externas
    
    C = Delta_x / (2.0 * sigma)
    
    y_novas = y.copy()
    
    for k in range(max_iter): #posicao equilibrio corda
        y_antigas = y_novas.copy()
        
        for i in range(1, N + 1):
            termo_gravidade_forca = C * (m[i-1] * g + f[i-1]) 
            
            if metodo == 'Jacobi':
                y_novas[i] = 0.5 * (y_antigas[i+1] + y_antigas[i-1]) - termo_gravidade_forca
            
            elif metodo == 'Gauss-Seidel':
                y_novas[i] = 0.5 * (y_antigas[i+1] + y_novas[i-1]) - termo_gravidade_forca
            
            else:
                raise ValueError("Método deve ser 'Jacobi' ou 'Gauss-Seidel'")

        residuo = np.max(np.abs(y_novas[1:N+1] - y_antigas[1:N+1]))
        if residuo < tol:
            break
        
        y = y_novas.copy()
        
    return y[1:N+1] 

def run_all_cases():
    L = 1.0
    N_valores = [10, 20, 40, 80]
    x_plot = lambda N: np.linspace(0, L, N + 2)
    
    plt.figure(figsize=(10, 6))
    plt.title(r'1.1 Forma de Equilíbrio - $\rho(x) = 1$ kg/m (Jacobi)')

    for N_val in N_valores:
        m_rho1, _ = calcular_massas(N_val)
        y_eq = resolver_equilibrio_iterativo(m_rho1, metodo='Jacobi')
        y_plot = np.concatenate(([0], y_eq, [0]))  #juntar 2 ou mais arrays
        plt.plot(x_plot(N_val), y_plot, marker='o', linestyle='-', markersize=4, label=f'N = {N_val}')

    plt.xlabel('Posição x (m)')
    plt.ylabel('Deslocamento y (m)')
    plt.grid(True)
    plt.legend()
    plt.show()

    plt.figure(figsize=(10, 6))
    plt.title(r'1.2 Forma de Equilíbrio - $\rho(x) = 0.5(1 + e^{-100(x-0.5)^2})$ (Jacobi)')

    for N_val in N_valores:
        _, m_rho2 = calcular_massas(N_val)
        y_eq = resolver_equilibrio_iterativo(m_rho2, metodo='Jacobi')
        y_plot = np.concatenate(([0], y_eq, [0])) 
        plt.plot(x_plot(N_val), y_plot, marker='o', linestyle='-', markersize=4, label=f'N = {N_val}')

    plt.xlabel('Posição x (m)')
    plt.ylabel('Deslocamento y (m)')
    plt.grid(True)
    plt.legend()
    plt.show()

    N = 80
    m_const, _ = calcular_massas(N)
    x_n = x_plot(N) 

    f_valores = [0.0, 0.5, 1.0, 2.0] 
    
    plt.figure(figsize=(12, 6))
    plt.subplot(1, 2, 1)
    plt.title(r'2.1.a Forma de Equilíbrio vs. $f_{39}$ em $i=39$ (Jacobi)')

    for f_val in f_valores:
        f_externas = np.zeros(N)
        f_externas[38] = f_val 
        
        y_eq = resolver_equilibrio_iterativo(m_const, metodo='Jacobi', forcas_externas=f_externas)
        y_plot = np.concatenate(([0], y_eq, [0]))
        plt.plot(x_n, y_plot, linestyle='-', label=f'$f_{{39}} = {f_val}$ N')
        
    plt.xlabel('Posição x (m)')
    plt.ylabel('Deslocamento y (m)')
    plt.grid(True)
    plt.legend()

    f_valores_plot = np.linspace(0, 5.0, 20) 
    deslocamentos = []
    for f_val in f_valores_plot:
        f_externas = np.zeros(N)
        f_externas[38] = f_val
        y_eq = resolver_equilibrio_iterativo(m_const, metodo='Jacobi', forcas_externas=f_externas)
        deslocamentos.append(y_eq[38])

    plt.subplot(1, 2, 2)
    plt.plot(f_valores_plot, deslocamentos, marker='o', markersize=5, linestyle='-', color='red')
    plt.title(r'2.1.b Deslocamento $y_{39}$ vs. Força $f_{39}$')
    plt.xlabel(r'Força Vertical para Baixo $f_{39}$ (N)')
    plt.ylabel(r'Deslocamento $y_{39}$ (m)')
    plt.grid(True)
    plt.tight_layout()
    plt.show()
    
    i_cima = 16 
    i_baixo = 29 

    F_valores = [0.2, 0.5, 1.0, 1.5]

    plt.figure(figsize=(10, 6))
    plt.title(r'2.2 Forma de Equilíbrio - Forças em $i=17$ (Cima) e $i=30$ (Baixo) (Gauss-Seidel)')

    for F_val in F_valores:
        f_externas = np.zeros(N)
        f_externas[i_cima] = -F_val 
        f_externas[i_baixo] = F_val 
        
        y_eq = resolver_equilibrio_iterativo(m_const, metodo='Gauss-Seidel', forcas_externas=f_externas)
        
        y_plot = np.concatenate(([0], y_eq, [0]))
        plt.plot(x_n, y_plot, linestyle='-', label=f'$F = {F_val}$ N')

    plt.xlabel('Posição x (m)')
    plt.ylabel('Deslocamento y (m)')
    plt.grid(True)
    plt.legend()
    plt.show()

    N = 80
    m_flut, f_flut = calcular_propriedades_flutuacao(N)
    x_n = x_plot(N)

    y_eq_flut = resolver_equilibrio_iterativo(m_flut, metodo='Gauss-Seidel', 
                                             forcas_externas=f_flut)

    plt.figure(figsize=(10, 6))
    plt.title(r'3. Forma de Equilíbrio - Corda na Água ($\bar{\rho}=900$, Flutuação, N=80, G-S)')

    y_plot = np.concatenate(([0], y_eq_flut, [0]))
    plt.plot(x_n, y_plot, marker='o', linestyle='-', markersize=4, label='Corda Submersa')

    plt.xlabel('Posição x (m)')
    plt.ylabel('Deslocamento y (m)')
    plt.grid(True)
    plt.legend()
    plt.show()

if __name__ == '__main__':
    run_all_cases()