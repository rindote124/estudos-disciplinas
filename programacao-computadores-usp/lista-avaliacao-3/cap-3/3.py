import numpy as np
import matplotlib.pyplot as plt

# solucao do sistema pra criterio de parada
EXACT_X = 0.9
EXACT_Y = 0.7

def jacobi_iteration_2x2(tolerance, max_iterations=10000, initial_guess=(0.0, 0.0)):
    x_k, y_k = initial_guess
    num_iterations = 0
    for k in range(max_iterations):
        x_k_plus_1 = (2.0 + y_k) / 3.0
        y_k_plus_1 = (1.0 + 2.0 * x_k) / 4.0
        
        error_x = abs(EXACT_X - x_k_plus_1)
        error_y = abs(EXACT_Y - y_k_plus_1)
        max_error = max(error_x, error_y)

        x_k, y_k = x_k_plus_1, y_k_plus_1
        num_iterations += 1

        if max_error < tolerance:
            break
            
    return x_k, y_k, num_iterations


tolerances = [10**-i for i in range(2, 9)] 
num_iterations_list = []

print("## 📊 Análise de Iterações vs. Erro (Epsilon) ##")
print("-" * 65)
print("| Epsilon (ε) | Iteraçõess | Vetor Solução Aproximada (x, y) |")
print("|-------------|-------------|---------------------------------|")


for eps in tolerances:
    sol_x, sol_y, num_iters = jacobi_iteration_2x2(eps)
    num_iterations_list.append(num_iters)
    
    sol_str = f"({sol_x:.8f}, {sol_y:.8f})"
    print(f"| {eps:.0e} | {num_iters:<11} | {sol_str} |")

print("-" * 65)
print(f"Solução Exata: ({EXACT_X}, {EXACT_Y})")


plt.figure(figsize=(10, 6))
plt.semilogx(tolerances, num_iterations_list, marker='o', linestyle='-', color='red', label='Jacobi 2x2')

plt.gca().invert_xaxis() # inverte o eixo horizontal 

plt.title('Número de Iterações do Método de Jacobi vs. Erro (ε)')
plt.xlabel(r'Erro ($\epsilon$ - Escala Logarítmica)')
plt.ylabel('Número de Iterações')
plt.grid(True, which="both", ls="--", alpha=0.7)
plt.xticks(tolerances, [f'$10^{{{np.log10(t):.0f}}}$' for t in tolerances]) #garente q vai mostra potencia formatada
plt.minorticks_off() #remove marcadores menores, deixa mais limpo o grafico
plt.legend()
plt.show()
