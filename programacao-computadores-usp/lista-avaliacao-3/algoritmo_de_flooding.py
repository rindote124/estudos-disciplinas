import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from collections import deque

flood_queue = deque()


def init_grid(N, obstacle_probability=0.4):
    grid = np.where(np.random.rand(N, N) < obstacle_probability, -1, 0) # -1 obstaculo, 0 vazio  # logica condicional 

    start_row, start_col = N // 2, N // 2 # ponto inicial
    
    grid[start_row, start_col] = 1 # ponto inicial != de obstaculo

    return grid, (start_row, start_col)

def update_grid(frame, grid, N):
    global flood_queue
    
    if not flood_queue:
        return 

    next_queue = deque() # responsavel por fzr o algoritmo rodar " camada por camada ", " linha por linha ", uniformemente 
    
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)] # as 4 direcoes

    while flood_queue:
        r, c = flood_queue.popleft() #remover e retornar um elemnto
        
        for dr, dc in directions:  #verifica vizinho dentro da grade 
            nr, nc = r + dr, c + dc
            
            if 0 <= nr < N and 0 <= nc < N:   #verifica vizinho vazio 
                if grid[nr, nc] == 0:
                    grid[nr, nc] = 2  #define como alagado 
                    next_queue.append((nr, nc))
    
    flood_queue = next_queue
    
    return

def run_animation(N, frames, interval):
    global flood_queue
    
    grid, start_pos = init_grid(N)
    
    flood_queue.clear()
    flood_queue.append(start_pos) 

    fig, ax = plt.subplots(figsize=(6, 6))
    
    cmap = plt.cm.colors.ListedColormap(['black', 'white', 'red', 'blue']) #define mapa de cores
    bounds = [-1.5, -0.5, 0.5, 1.5, 2.5] # normalizar o limite de cores ( mapeada de forma nao gradual )
    norm = plt.cm.colors.BoundaryNorm(bounds, cmap.N)

    img = ax.imshow(grid, cmap=cmap, norm=norm, interpolation='nearest')
    
    ax.set_title(f"Percolação e Alagamento Aleatório {N}x{N}")
    ax.set_xticks(np.arange(N))
    ax.set_yticks(np.arange(N))
    ax.set_xticklabels([])
    ax.set_yticklabels([])
    ax.tick_params(length=0) 

    def animate(frame):
        update_grid(frame, grid, N) 
        
        img.set_data(grid)
        
        return [img] 

    anim = FuncAnimation(
        fig, 
        animate, 
        frames=frames, 
        interval=interval, 
        blit=True,
        repeat=False
    )
    
    plt.show()

N_GRID = 50


MAX_FRAMES = N_GRID * N_GRID
INTERVAL_MS = 100 


run_animation(N=N_GRID, frames=MAX_FRAMES, interval=INTERVAL_MS)