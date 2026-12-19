import numpy as np

def jacobi(A, b, x0, max_iter=100, tol=1e-6):
    n = len(b)
    x = x0.copy()  
    x_new = np.zeros(n)  

    for i in range(n):  #verificacao da diagonal dominante
        diag_val = abs(A[i, i])
        sum_row_abs = np.sum(abs(A[i, :])) - diag_val
        if diag_val <= sum_row_abs:
            print("Atenção: A matriz A não é estritamente diagonal dominante. A convergência não é garantida.")
            break

    print(f"Iniciando Método de Jacobi com x0 = {x0}")

    for k in range(1, max_iter + 1):
        x_new = np.copy(x)  

        for i in range(n):
            sum_val = np.dot(A[i, :], x) - A[i, i] * x[i]  #mult de matriz e produto escalar

            if A[i, i] == 0:
                raise ValueError(f"O elemento diagonal A[{i}, {i}] é zero. O método de Jacobi falha.")
                
            x_new[i] = (b[i] - sum_val) / A[i, i]

        erro_relativo = np.linalg.norm(x_new - x, ord=np.inf) / np.linalg.norm(x_new, ord=np.inf) # valor infinito positivo 
        
        x = x_new.copy()

        print(f"Iteração {k:02d}: x = {x}, Erro Relativo: {erro_relativo:.8f}")

        if erro_relativo < tol:
            print(f"\nConvergência alcançada em {k} iterações com erro relativo de {erro_relativo:.8f}.")
            return x, k

    print(f"\nNúmero máximo de iterações ({max_iter}) alcançado. A solução pode não ter convergido.")
    return x, max_iter

A = np.array([
    [4.0, -1.0, 0.0],
    [-1.0, 4.0, -1.0],
    [0.0, -1.0, 4.0]
])

b = np.array([1.0, 2.0, 3.0])

x0 = np.zeros(3)

try:
    solucao_jacobi, num_iteracoes = jacobi(A, b, x0, max_iter=50, tol=1e-5)
    print("\n--- Resultado Final ---")
    print(f"Solução: x = {solucao_jacobi}")
    print(f"Total de iterações: {num_iteracoes}")

    solucao_analitica = np.linalg.solve(A, b)  # resolver sistemas de euqacoes lineares
    print(f"Solução Analítica (np.linalg.solve): {solucao_analitica}")

except ValueError as e:
    print(f"ERRO: {e}")