import numpy as np

def jacobi_3x3(A, b, x0, tol=1e-6, max_iter=100):
    n = len(b)
    x = x0.copy() 
    x_new = np.zeros(n)  

    print("Iteração | x | y | z | Erro Máximo")
    print("-" * 50)

    for k in range(1, max_iter + 1):
        x_new[0] = (b[0] + A[0, 1] * x[1] + A[0, 2] * x[2]) / A[0, 0]
        
        x_new[1] = (b[1] + A[1, 0] * x[0] + A[1, 2] * x[2]) / A[1, 1]
        
        x_new[2] = (b[2] + A[2, 0] * x[0] + A[2, 1] * x[1]) / A[2, 2]

        error = np.max(np.abs(x_new - x))
        
        print(f"{k:8} | {x_new[0]:.6f} | {x_new[1]:.6f} | {x_new[2]:.6f} | {error:.6e}")

        if error < tol:
            return x_new, k

        x = x_new.copy()

    print(f"\nAtingido o número máximo de iterações ({max_iter}).")
    return x, max_iter

A = np.array([
    [ 3., -1., -1.],
    [-1.,  3., -1.],
    [-1., -1.,  3.]
])

b = np.array([1., 2., 3.])

x0 = np.array([0., 0., 0.])

tolerancia = 1e-6

print(" Executando o Método de Jacobi...")
solucao, iteracoes = jacobi_3x3(A, b, x0, tol=tolerancia)

print("\n--- Resultado Final ---")
print(f"Solução aproximada após {iteracoes} iterações:")
print(f"x ≈ {solucao[0]:.6f}")
print(f"y ≈ {solucao[1]:.6f}")
print(f"z ≈ {solucao[2]:.6f}")

verificacao = A @ solucao
print(f"\nVerificação (A * x): {verificacao}")