import numpy as np 
import matplotlib.pyplot as plt 

def plot_dice_sum_histogram(N, M):
    lances = np.random.randint(1, 7, size=(N, M))
    S = np.sum(lances, axis=1) # axis = 1 chega linha horizontal, axis = 0 chega linha vertical 
    min_sum = M
    max_sum = 6 * M 
    bins = np.arange(min_sum, max_sum + 2) # min sum e max sum, sao a soma minima e maxima possivel pro histograma(aq ta +2 em vez de +1, pq os parametros do np.arange, inclui o min e exclui o max, aquele negocio de 1 a 5, na vdd vai ate o 4). ( é 6 pq é um dado, de 6 lados)
    counts, bins = np.histogram(S, bins=bins) # np.arange, é tipo o range(), porem transforma a variavel em array espacada uniformemente, ai aceita 3 parametros, min, max(o max tem o negocio de 4 q na vdd vai ate o 3), e espacamento q costuma ser 1, counts é um array q contem o numero de ocorrencias, no histograma é a altura de cada barra, e os bins sao a largura da barra. tmb array
    plt.figure(figsize= (10, 6))
    plt.stairs(counts, bins, fill=True, alpha=0.7 ) # fill é pra preencher a area sobre os degraus(False deixaria transparente), sem ele so desenharia a linha, o alpha é a intensidade da cor, 0 transparente 1 muito escuro.

    plt.title(f'distribuicao da soma de {M} dados, N = {N} realizacoes') #o f é igual .format, porem mais estetico e moderno 
    plt.xlabel('soma dos valores S ')
    plt.ylabel('frequencia de contagem ')
    plt.grid(axis = 'y', linestyle = '--', alpha = 0.6) # aq o axis é pra definir o eixo q tem as linhas de fundo do grafico, se colar both é no x e y. linestyle é o estilo da linha, " -- " = tracejado, ai tem varios tipos
    plt.xlim(min_sum - 1 , max_sum + 1 ) # o plt.xlim define limites minimos e maximos, do eixo x do grafico, aq no caso usou os parametros q queremos, pra nosso caso atual os limites sao min_sum e max_sum, o +1 e -1 é so pra barra n ficar colada no eixo.
    plt.show()

M_values = [2, 4, 8]
N_values = [10**exp for exp in range(2, 8)] 

for M in M_values:
    for N in N_values:
        plot_dice_sum_histogram(N,M) 