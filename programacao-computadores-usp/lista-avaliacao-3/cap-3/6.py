import numpy as np
import matplotlib.pyplot as plt


#processo iterativo de newton

def f(x):
    return x * np.exp(-x**2) - 0.1

def df(x):
    return np.exp(-x**2) * (1 - 2 * x**2)

x_plot = np.linspace(-1, 2, 500)
y_plot = f(x_plot)

plt.figure(figsize=(10, 6))
plt.plot(x_plot, y_plot, label='$f(x) = x e^{-x^2} - 0.1$')
plt.axhline(0, color='red', linestyle='--', linewidth=0.8, label='y = 0 (Eixo x)')
plt.axvline(0, color='gray', linestyle=':', linewidth=0.5)
plt.title('Gráfico de $f(x)$ no Intervalo $[-1, 2]$')
plt.xlabel('x')
plt.ylabel('f(x)')
plt.grid(True, which='both', linestyle='--')
plt.legend()
plt.show()

def newton_method(f, df, x0, epsilon, max_iter=100):
    x_k = x0
    iterations = 0

    print(f"\n--- Iniciando com x0 = {x0} ---")

    for k in range(max_iter):
        f_val = f(x_k)
        df_val = df(x_k)

        if np.isclose(df_val, 0): #comparacao de igualdade aproximada
            print(f"Atenção: Derivada próxima de zero em x_{k} = {x_k:.6f}. O método pode não convergir.")
            return x_k, k + 1

        x_next = x_k - f_val / df_val
        iterations = k + 1

        if np.abs(x_next - x_k) < epsilon:
            print(f"Convergência alcançada. |x_{k+1} - x_{k}| < {epsilon}")
            break

        x_k = x_next

    else:
        print(f"O método não convergiu após {max_iter} iterações.")

    return x_k, iterations

x0_raiz1 = 0.1

x0_raiz2 = 1.6

epsilon = 1e-6 

print(f"\n Parâmetros: Erro (ε) = {epsilon}")

raiz1, iter1 = newton_method(f, df, x0_raiz1, epsilon)
print(f"\n Raiz 1 Encontrada (x0={x0_raiz1}): {raiz1:.8f}")
print(f" Número de Iterações para Raiz 1: {iter1}")
print(f"Valor de f(x) na Raiz 1: {f(raiz1):.2e}")

raiz2, iter2 = newton_method(f, df, x0_raiz2, epsilon)
print(f"\n Raiz 2 Encontrada (x0={x0_raiz2}): {raiz2:.8f}")
print(f" Número de Iterações para Raiz 2: {iter2}")
print(f"Valor de f(x) na Raiz 2: {f(raiz2):.2e}")