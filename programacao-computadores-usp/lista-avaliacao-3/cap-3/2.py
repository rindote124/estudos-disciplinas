import numpy as np
import matplotlib.pyplot as plt

#objetivo >> executar um processo de iteracao de ponto fixo 

def phi(x):
    return 1.0 / np.sqrt(x)


x0 = 0.75          
max_iterations = 10
tolerance = 1e-6


print(f"--- Processo de Iteração de Ponto Fixo para phi(x) = 1/sqrt(x) ---")
print(f"Ponto Inicial (x0) = {x0}")
print("-" * 50)

x_history = [x0]
x_current = x0

for k in range(max_iterations):
    try:
        x_next = phi(x_current)
        print(f"k = {k}: x_{k+1} = {x_next:.10f}") 

        x_history.append(x_next)

        if abs(x_next - x_current) < tolerance:
            print(f"\nConvergência alcançada. Ponto fixo aproximado: {x_next:.10f}")
            break

        x_current = x_next # atualiza valor para proxima iteracao 
     
    except Exception as e:
        print(f"\nErro no cálculo na iteração {k}: {e}")
        break
else:
    print(f"\nMáximo de {max_iterations} iterações alcançado (tolerância não atingida).")


plt.figure(figsize=(8, 8))


x_min = 0.5
x_max = 1.8
x_vals = np.linspace(x_min, x_max, 400)


plt.plot(x_vals, x_vals, label='$y = x$ (Identidade)', color='green', linestyle='--') #linha da identidade


plt.plot(x_vals, phi(x_vals), label=r'$\varphi(x) = 1/\sqrt{x}$', color='blue')  #linha da funcao da iteracao 

for k in range(len(x_history) - 1):
    x_k = x_history[k] #pega um valor
    x_k_plus_1 = x_history[k+1] # dps pega seu sucessor 

    # linha vertical
    plt.plot([x_k, x_k], [x_k, x_k_plus_1], 'r-', linewidth=1.0)

    # linha horizontal
    plt.plot([x_k, x_k_plus_1], [x_k_plus_1, x_k_plus_1], 'r-', linewidth=1.0)
    
    plt.plot(x_k, x_k, 'ro', markersize=3) #marca os pontos de iteracao 
    

plt.plot(x_history[0], x_history[0], 'ko', markersize=5, label='$x_0$')


plt.title('Processo de Iteração de Ponto Fixo (Teia de Aranha)')
plt.xlabel('$x$')
plt.ylabel('$y$')
plt.grid(True, which='both', linestyle=':', linewidth=0.5)
plt.axhline(0, color='black', linewidth=0.5)
plt.axvline(0, color='black', linewidth=0.5)
plt.legend()
plt.gca().set_aspect('equal', adjustable='box') 
plt.show()

print("\nGráfico gerado (cobweb plot) ilustrando a convergência para o ponto fixo alfa = 1.")