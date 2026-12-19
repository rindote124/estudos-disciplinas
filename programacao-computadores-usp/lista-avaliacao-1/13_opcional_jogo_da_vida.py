import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation

#funcoes do Jogo

def check_neighbors(grid, i, j):

#conta numero de vizinhos vivo numa grade toroidal
    
    total_neighbors = 0
    N = grid.shape[0]

    # itera sobre os 8 vizinhos da célula
    for x in range(-1, 2):
        for y in range(-1, 2):
            # Ignora a própria célula
            if x == 0 and y == 0:
                continue

            # Usa o operador módulo (%) para criar o efeito toroidal
            neighbor_i = (i + x) % N
            neighbor_j = (j + y) % N

            total_neighbors += grid[neighbor_i][neighbor_j]
    
    return total_neighbors


def update_grid(grid):
    
    # calcula a proxima geracao da grade com base nas regras do jogo
    
    # Cria uma copia da grade para armazenar a próxima geração com base no estado da grade no inicio do turno
    new_grid = grid.copy()

    N = grid.shape[0]
    for i in range(N):
        for j in range(N):
            neighbors = check_neighbors(grid, i, j)

            # regras de transicao
            if grid[i][j] == 1:  # se celula viva
                if neighbors < 2 or neighbors > 3:
                    new_grid[i][j] = 0  # morre por solidao ou superpopu
            else:  # Se celula tiver morta
                if neighbors == 3:
                    new_grid[i][j] = 1  # torna se viva por reprodu

    return new_grid

# animacao

def update(frame, img, grid):
    """
    Função de atualização para cada quadro da animação.
    """
    # proxima geracao de grade
    updated_grid = update_grid(grid)
    
    # atualiza grade
    grid[:] = updated_grid[:]

    # atualiza imagem
    img.set_array(grid)
    
    # titulo enunciado
    plt.title(f"Jogo da Vida - Frame {frame}")

    return [img]


# config e execucao 

if __name__ == "__main__":
    #tamanho grade
    N = 100

    p0, p1 = 0.8, 0.2

    # cria grade inicial aleatoria
    grid = np.random.choice([0, 1], N * N, p=[p0, p1]).reshape(N, N)

    fig, ax = plt.subplots()
    ax.set_xticks([])  # remove os ticks do eixo x
    ax.set_yticks([])  # remove os ticks do eixo y
    img = ax.imshow(grid, cmap='binary', interpolation='nearest')

    # cria e exectua a animacao 
    ani = animation.FuncAnimation(
        fig, 
        update, 
        frames=200, 
        fargs=(img, grid), 
        interval=50
    )

    plt.show()