import cv2
import numpy as np
import matplotlib.pyplot as plt

try:
    img_colorida = cv2.imread('/content/concrete.jpg')
    
    if img_colorida is None:
        raise FileNotFoundError("Erro ao carregar a imagem. Verifique o caminho.")
    
    img_original_gray = cv2.cvtColor(img_colorida, cv2.COLOR_BGR2GRAY) #converte imagem para cinza 
    
except FileNotFoundError as e:
    print(e)
    print("\nUsando uma imagem de teste para demonstrar o algoritmo.")
    img_original_gray = np.zeros((100, 200), dtype=np.uint8)
    img_original_gray[:, :100] = 30  
    img_original_gray[:, 100:] = 200 


h, w = img_original_gray.shape 

y_start = h // 4  #recorte
y_end = h - h // 4
x_start = w // 4
x_end = w - w // 4

recortada = img_original_gray[y_start:y_end, x_start:x_end].astype(np.float64)
print(f"\nTamanho da imagem original: {h}x{w} pixels")
print(f"Tamanho da imagem recortada: {recortada.shape[0]}x{recortada.shape[1]} pixels")


def estimar_fracao_agregados(img_recortada, limiar_valor):

    img_normalizada = img_recortada / 255.0

    img_binaria = (img_normalizada < limiar_valor) * 1.0
    
    total_pixels_agregado = np.sum(img_binaria)
    total_pixels_imagem = img_binaria.size
    
    fracao_agregados = total_pixels_agregado / total_pixels_imagem
    
    return fracao_agregados, img_binaria

limiares_a_testar = np.linspace(0.1, 0.7, 7)
resultados = {}

print("\n--- Análise de Resultados ---")
for limiar in limiares_a_testar:
    fracao, _ = estimar_fracao_agregados(recortada, limiar)
    resultados[limiar] = fracao
    print(f"Limiar (normalizado): {limiar:.2f} (Equivalente em 8 bits: {limiar * 255:.0f}) -> Fração de Agregados: {fracao:.4f}")

print("--------------------------")

plt.figure(figsize=(12, 5))

plt.subplot(1, 2, 1)
plt.plot(list(resultados.keys()), list(resultados.values()), marker='o')
plt.title('Fração de Agregados vs. Limiar de Cinza')
plt.xlabel('Valor do Limiar (Normalizado, 0-1)')
plt.ylabel('Fração de Agregados (Área)')
plt.grid(True)

exemplo_limiar = 0.3
fracao_exemplo, img_binaria_exemplo = estimar_fracao_agregados(recortada, exemplo_limiar)

plt.subplot(1, 2, 2)
plt.imshow(recortada, cmap='gray')

img_display = np.zeros((recortada.shape[0], recortada.shape[1], 3), dtype=np.uint8) #converte array para um dado sem sinal de 8bit ( sem sinal pq e so numero positivo ) e  #cria uma camada RGB transparente para sobrepor o resultado da segmentacao 
img_display[img_binaria_exemplo == 1.0] = [255, 0, 0] #aonde for == 1 vai pintar de 255 = vermelho

plt.imshow(img_display, alpha=0.5)
plt.title(f'Segmentação (Limiar={exemplo_limiar:.2f})\nAgregado em Vermelho')
plt.axis('off')

plt.tight_layout()
plt.show()