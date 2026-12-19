from collections import defaultdict
import random

edges_original = [
    (0,1), (1,3), (1,2), (2,4), (2,6),
    (6,5), (6,7), (7,8), (8,9)
]

def construir_grafico(edges):
    grafico = defaultdict(list) # cria grafico ge  list adja
    for u, v in edges: 
        grafico[u].append(v) 
        grafico[v].append(u)
    return dict(grafico)

grafico = construir_grafico(edges_original)
print(grafico)

def simula_andar(grafico, no_inicial, no_fim):
    caminho = [no_inicial]
    visitado = {no_inicial} # fora def 
    no_atual = no_inicial
    while no_atual != no_fim:
        todos_vizinhos = grafico.get(no_atual, []) 
        avaliar_vizinhos = [
            vizinhos
            for vizinhos in todos_vizinhos
            if vizinhos not in visitado    
        ]
        if not avaliar_vizinhos:
            return None 
        
        proximo_no = random.choice(avaliar_vizinhos) #so ve a opcoes
        caminho.append(proximo_no)
        visitado.add(proximo_no) # adiciona pra condicao 
        no_atual = proximo_no
    return caminho

def simulacao_corrida(grafico, no_inicial, no_fim, M):
    cont_sucesso = 0
    caminhos_sucesso = []
    for _ in range(M):
        caminho = simula_andar(grafico, no_inicial, no_fim)
        if caminho is not None: 
            cont_sucesso += 1
            caminhos_sucesso.append(caminho)
    estimar_probabilidade = cont_sucesso / M if M > 0 else 0 
    return cont_sucesso, M, estimar_probabilidade, caminhos_sucesso


no_inicial = 0
no_fim = 9
num_experimentos = 10000

grafico_original = construir_grafico(edges_original)

sucessos, total_m, prob, caminhos = simulacao_corrida(   # realoca valores
    grafico_original, no_inicial, no_fim, num_experimentos
)

print("-" * 50)
print(f"--- SIMULAÇÃO DO GRAFO ORIGINAL (N={no_fim+1}) ---")
print(f"Nós de Início (0) e Fim ({no_fim})")
print(f"Total de Experimentos (M): {total_m:,}")
print(f"Caminhadas de Sucesso: {sucessos:,}")
print("-" * 50)
print(f"PROBABILIDADE ESTIMADA: {prob:.4f}")
print("-" * 50)

print(f"Exemplos de Caminhos de Sucesso ({len(caminhos)} no total):")
for i, path in enumerate(caminhos[:5]): #    ??
    print(f"  Caminho {i+1}: {' -> '.join(map(str, path))}") # ??
print("-" * 50)

edges_grafo_1 = [(0,1), (1,2), (2,9)]

edges_grafo_2 = [
    (0,1), (0,2), (0,3), (1,9), (2,9),
    (3,4), (4,5), (5,6), (6,7), (7,8), (8,9)
]

todos_grafos = {
    'original': edges_original, 
    'curto': edges_grafo_1,
    'complexo' : edges_grafo_2
}

for name, edges in todos_grafos.items():  
    grafico_original = construir_grafico(edges_original)
    successes, total_m, prob, paths = simulacao_corrida(
        grafico_original, no_inicial, no_fim, num_experimentos
    )

print("=" * 60)
print(f"--- RESULTADOS PARA: {name} ---")
print(f"Nós (0) -> ({no_fim}). | Experimentos (M): {total_m:,}")
print("-" * 60)
print(f"  Sucessos: {successes:,}")
print(f"  PROBABILIDADE ESTIMADA: {prob:.4f}")

if paths:
        print(f"  Exemplo de Caminho: {' -> '.join(map(str, paths[0]))}")
else:
        print("  Nenhum caminho de sucesso encontrado.")
print("=" * 60)