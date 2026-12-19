import numpy as np

#implementar o metodo das potencias 

def power_method(A, x0, num_iterations=50, tolerance=1e-8):
    n = A.shape[0] #numero de elementos 
    
    x_k = x0 / np.linalg.norm(x0)
    lambda_k = 0.0 
    
    print("-" * 50)
    print(f"Dimensão da Matriz: {n}x{n}")
    print(f"Vetor Inicial x0 (Normalizado):\n{x_k}\n")

    for k in range(num_iterations):
        y_k_plus_1 = A @ x_k

        norm_y = np.linalg.norm(y_k_plus_1)
        x_k_plus_1 = y_k_plus_1 / norm_y

        lambda_k_plus_1 = x_k_plus_1.T @ y_k_plus_1

        if abs(lambda_k_plus_1 - lambda_k) < tolerance:
            print(f"Convergiu na iteração {k+1}.")
            print(f"Diferença no Autovalor |λ_{k+1} - λ_k|: {abs(lambda_k_plus_1 - lambda_k):.10e}")
            break

        lambda_k = lambda_k_plus_1
        x_k = x_k_plus_1
    else:
        print(f"Não convergiu em {num_iterations} iterações (Tolerância {tolerance:.0e}).")

    print(f"\nAutovalor Estimado (λ): {lambda_k_plus_1:.8f}")
    print(f"Autovetor Estimado (x):\n{np.array2string(x_k_plus_1, precision=8)}")
    print("-" * 50 + "\n")

    return lambda_k_plus_1, x_k_plus_1

print("--- RESOLUÇÃO: MATRIZ A FIXA ---")
A1 = np.array([
    [1.0, 0.0, 0.0],
    [0.0, 2.0, 0.0],
    [0.0, 0.0, 3.0]
])

x0_1_raw = np.array([1.0, 1.0, 1.0])

print("Matriz A1:")
print(A1)
lambda_1, x_1 = power_method(A1, x0_1_raw)

n = 5 
a_values = np.random.uniform(0.0, 1.0, n)
A2 = np.diag(a_values)  #extrair e construir matriz diagonal 

lambda_dominant_theory = np.max(a_values)
max_index = np.argmax(a_values)

x0_2_raw = np.random.uniform(0.0, 1.0, n)

print("--- RESOLUÇÃO: MATRIZ A DIAGONAL RANDÔMICA ---")
print(f"Valores a_i gerados (A2 = diag(a_i)):")
print(np.array2string(a_values, precision=6)) #converte array para string
print(f"\nTeórico (max(a_i)): {lambda_dominant_theory:.6f} (na posição {max_index + 1})")

lambda_2, x_2 = power_method(A2, x0_2_raw)

print(f"Resultado do Método (λ): {lambda_2:.6f}")
print(f"Resultado Teórico (λ): {lambda_dominant_theory:.6f}")