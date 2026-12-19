import numpy as np
import matplotlib.pyplot as plt
import random

# --- Parâmetros do Exercício ---
GRID_SIZE = 400
GRID_CENTER = GRID_SIZE // 2
D = 180  # Distância mínima de spawn > 180 do centro
GRID_LIMIT = GRID_SIZE - 1

# Número de partículas a serem adicionadas ao agregado (Neste caso, 5000 para um bom fractal)
N_PARTICLES = 5000

# --- Inicialização da Grade e do Agregado ---

# A grade representa o espaço 400x400.
# Usaremos 0 para célula vazia e 1 para partícula no agregado.
grid = np.zeros((GRID_SIZE, GRID_SIZE), dtype=int)

# 1. Colocar uma partícula no centro da grade (o "seed" inicial)
seed_x, seed_y = GRID_CENTER, GRID_CENTER
grid[seed_y, seed_x] = 1

# Lista para armazenar as coordenadas (x, y) das partículas do agregado para plotagem
aggregate_particles = [(seed_x - GRID_CENTER, seed_y - GRID_CENTER)] # Coordenadas centradas em 0

def spawn_particle():
    """Gera uma posição (x, y) aleatória que está a uma distância > D do centro."""
    while True:
        # Escolhe um ângulo aleatório
        angle = random.uniform(0, 2 * np.pi)
        
        # Gera uma distância aleatória entre D e o limite da grade (aproximado)
        # O raio máximo razoável é o raio da grade, que é cerca de 200 * sqrt(2) ~ 282
        radius = random.uniform(D, GRID_CENTER * np.sqrt(2)) 
        
        # Converte coordenadas polares para cartesianas (centradas em GRID_CENTER)
        x = int(GRID_CENTER + radius * np.cos(angle))
        y = int(GRID_CENTER + radius * np.sin(angle))
        
        # Verifica se a posição está dentro dos limites da grade 
        if 0 <= x <= GRID_LIMIT and 0 <= y <= GRID_LIMIT:
            return x, y

def is_adjacent_to_aggregate(x, y):
    """Verifica se a posição (x, y) tem um vizinho que faz parte do agregado."""
    
    # Movimentos possíveis (vizinhos de Moore, incluindo diagonais, para simulação 2D)
    # Se quiser apenas vizinhos de von Neumann (cima, baixo, esquerda, direita):
    # dx = [0, 0, 1, -1]; dy = [1, -1, 0, 0]
    
    # Vizinhos de Moore:
    for dx in [-1, 0, 1]:
        for dy in [-1, 0, 1]:
            if dx == 0 and dy == 0:
                continue
            
            nx, ny = x + dx, y + dy
            
            # Verifica se o vizinho está dentro da grade
            if 0 <= nx <= GRID_LIMIT and 0 <= ny <= GRID_LIMIT:
                # Se o vizinho é uma partícula do agregado (valor 1 na grade)
                if grid[ny, nx] == 1:
                    return True
    return False

# --- Loop Principal da Simulação ---
print(f"Iniciando simulação DLA com {N_PARTICLES} partículas...")
particle_count = 1

while particle_count < N_PARTICLES:
    # 2. e 3. Tomar uma partícula em posição aleatória (> D do centro)
    current_x, current_y = spawn_particle()
    
    # 4. Executar a caminhada aleatória
    while True:
        # Movimento Browniano (passeio aleatório - escolhe uma direção aleatória)
        direction = random.choice([(-1, 0), (1, 0), (0, -1), (0, 1)]) # Cima, Baixo, Esquerda, Direita
        
        new_x = current_x + direction[0]
        new_y = current_y + direction[1]
        
        # 5. Condição de parada (Finalizada a caminhada):
        
        # A) Se a partícula sai da grade (sai do limite de 400x400)
        if not (0 <= new_x <= GRID_LIMIT and 0 <= new_y <= GRID_LIMIT):
            # "Saiu da grade", para esta partícula e gera a próxima
            break
            
        # B) Se a partícula "gruda" a uma partícula do agregado (vizinho)
        if is_adjacent_to_aggregate(new_x, new_y):
            # A posição anterior (current_x, current_y) é onde ela gruda
            grid[current_y, current_x] = 1
            aggregate_particles.append((current_x - GRID_CENTER, current_y - GRID_CENTER))
            particle_count += 1
            
            if particle_count % 100 == 0:
                print(f"Partículas no agregado: {particle_count}/{N_PARTICLES}")
            
            # Partícula adicionada, para a caminhada e gera a próxima
            break
            
        # Continua a caminhada
        current_x, current_y = new_x, new_y

print("Simulação concluída!")

# --- 6. Visualização do Resultado ---
x_coords = [p[0] for p in aggregate_particles]
y_coords = [p[1] for p in aggregate_particles]

plt.figure(figsize=(10, 10))
# Usamos 's' pequeno (tamanho do marcador) e alpha (transparência)
plt.scatter(x_coords, y_coords, color='blue', s=1, alpha=0.8)

# Configurações do gráfico para se parecer com a Figure 2.5
plt.title(f"Agregado por Difusão Limitada (DLA) com {N_PARTICLES} partículas")
plt.xlabel("Coordenada X")
plt.ylabel("Coordenada Y")
plt.grid(False)

# Ajusta os limites para o intervalo de -200 a 200, como na figura.
plt.xlim(-GRID_CENTER, GRID_CENTER)
plt.ylim(-GRID_CENTER, GRID_CENTER)
plt.gca().set_aspect('equal', adjustable='box') # Garante que os eixos tenham a mesma escala
plt.show()