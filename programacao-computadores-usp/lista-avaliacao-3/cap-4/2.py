import numpy as np
import matplotlib.pyplot as plt

nome_do_arquivo = 'stinkbug.png'
NUM_MANCHAS = 10  
RAIO_MANCHA = 30  

try:
    img = plt.imread(nome_do_arquivo)

    img = img.astype(np.float64) / img.max() 
    
    print(f"Imagem '{nome_do_arquivo}' carregada. Dimensões: {img.shape}")
except FileNotFoundError:
    print(f"ERRO: Arquivo '{nome_do_arquivo}' não encontrado. Certifique-se de que está no diretório correto.")
    exit()


if img.ndim == 3:  #chegar dimensoes ( tons )
    H, W, C = img.shape #altura largura
    
    img_modificada = img.copy() 
else:
    H, W = img.shape
    C = 1 
    img_modificada = np.stack([img.copy()]*3, axis=2) #junta arrays

centros_x = np.random.randint(RAIO_MANCHA, W - RAIO_MANCHA, NUM_MANCHAS * 2)
centros_y = np.random.randint(RAIO_MANCHA, H - RAIO_MANCHA, NUM_MANCHAS * 2)

y, x = np.mgrid[0:H, 0:W]  #construtor arrays multidimensionais 

for i in range(NUM_MANCHAS * 2):
    cx, cy = centros_x[i], centros_y[i]
    
    distancia = np.sqrt((x - cx)**2 + (y - cy)**2)
    mascara_circular = distancia <= RAIO_MANCHA
    
    if i < NUM_MANCHAS:
        cor_mancha = 1.0  
    else:
        cor_mancha = 0.0
        
    img_modificada[mascara_circular] = cor_mancha

fig, axes = plt.subplots(1, 2, figsize=(12, 6))
fig.suptitle('Imagem Original vs. Imagem com Manchas Circulares Aleatórias', fontsize=16)

axes[0].imshow(img)
axes[0].set_title('Imagem Original')
axes[0].axis('off')

axes[1].imshow(img_modificada)
axes[1].set_title(f'Imagem com {NUM_MANCHAS} Manchas Brancas e {NUM_MANCHAS} Pretas (Raio: {RAIO_MANCHA})')
axes[1].axis('off')

plt.tight_layout()
plt.show()