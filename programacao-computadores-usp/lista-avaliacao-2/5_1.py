import numpy as np 
import matplotlib.pyplot as plt 
import pandas as pd 

def f(x):
    return 1 + 1/2 * (np.sin(2 * x))**3 

def g(x): 
    return 3 + 1/2 * (np.cos(3 * x))**5

def p_e(y):
    return 0.64* y**2 - 2.88 * y + 2.24

def p_d(y):
    return 2 * np.pi + ((-0.64 * y**2) + 2.88 * y - 2.24)

X_min = -1.0 
X_max = 2 * np.pi + 1.0 

Y_min ,Y_max = 0.5, 3.5 
Area_Box = (X_max - X_min ) * ( Y_max - Y_min)

N = 50000
x_coords =np.random.uniform(X_min, X_max, N)
y_coords =np.random.uniform(Y_min, Y_max, N)



inside =(y_coords >= f(x_coords)) & \
        (y_coords <= g(x_coords)) & \
        (x_coords >= p_e(y_coords)) & \
        (x_coords <= p_d(y_coords))
  
N_dentro = np.sum(inside)

MC = Area_Box * ( N_dentro / N )

print(f"Número de pontos (N): {N}")
print(f"Pontos dentro da região (N_inside): {inside}")
print(f"Área da Bounding Box: {Area_Box:.4f}")
print(f"Estimativa da Área por Monte Carlo: {MC:.4f}")

X_plot = np.linspace(X_min, X_max, 1000)
Y_plot_parabolas = np.linspace(Y_min, Y_max, 1000)

x_in = x_coords[inside]
y_in = y_coords[inside]
x_out = x_coords[~inside]
y_out = y_coords[~inside]

plottable_out_mask = (x_out >= p_e(y_out)) & (x_out <= p_d(y_out)) #

x_out_plot = x_out[plottable_out_mask]
y_out_plot = y_out[plottable_out_mask]

plt.figure(figsize=(10, 6))
plt.plot([X_min, X_max, X_max, X_min, X_min], [Y_min, Y_min, Y_max, Y_max, Y_min], 'k--', linewidth=0.8, label='Bounding Box') # pq varios x min e x man, pq o k
plt.plot(X_plot, f(X_plot), 'b-', linewidth=2, label='f(x)') # oq e esse line width 
plt.plot(X_plot, g(X_plot), 'b-', linewidth=2, label='g(x)')

plt.fill_between(X_plot, f(X_plot), g(X_plot), color='lightblue', alpha=0.3) #preenche area 

plt.plot(p_e(Y_plot_parabolas), Y_plot_parabolas, 'r-', linewidth=2, label='Parábolas')
plt.plot(p_d(Y_plot_parabolas), Y_plot_parabolas, 'r-', linewidth=2) #espessura

plt.scatter(x_out, y_out, color='lightgray', s=2.0, label='Pontos Fora')
plt.scatter(x_in, y_in, color='green', s=2.0, label='Pontos Dentro')

plt.title(f'Método Monte Carlo para Área da Região (N={N})')
plt.xlabel('x')
plt.ylabel('y')
plt.legend(markerscale=10) # ve isso tmb
plt.grid(True, linestyle=':', alpha=0.6)
plt.axis('equal') # ve oq isso singifica 
plt.xlim(X_min - 0.5, X_max + 0.5)
plt.ylim(Y_min - 0.5, Y_max + 0.5)
plt.show()




N_values = [10**3, 10**4, 10**5, 5*10**5, 10**6] 
results = []

for N in N_values:

    x_coords = np.random.uniform(X_min, X_max, N)
    y_coords = np.random.uniform(Y_min, Y_max, N)
    
   
    inside = (y_coords >= f(x_coords)) & \
             (y_coords <= g(x_coords)) & \
             (x_coords >= p_e(y_coords)) & \
             (x_coords <= p_d(y_coords))
    
    N_inside = np.sum(inside)
    Area_MC = Area_Box * (N_inside / N)
    
    results.append({
        'N (Pontos)': N,
        'N_inside': N_inside,
        'Razão (N_inside/N)': N_inside / N,
        'Área MC Estimada': f"{Area_MC:.6f}" # Formato de string para visualização
    })

df_results = pd.DataFrame(results)
print("\n--- Tabela de Convergência do Método Monte Carlo ---")
print(df_results.to_markdown(index=False)) # Usando markdown para formatar a tabela