import numpy as np
import matplotlib.pyplot as plt

nome_do_arquivo = 'stinkbug.png'

try:
    img = plt.imread(nome_do_arquivo)
    print(f"Imagem '{nome_do_arquivo}' carregada com sucesso.")
    print(f"Dimensões de IMG: {img.shape}")

except FileNotFoundError:
    print(f"ERRO: Arquivo '{nome_do_arquivo}' não encontrado.")
    print("Certifique-se de que a imagem está no mesmo diretório do script.")
    exit() 
except Exception as e:
    print(f"Ocorreu um erro ao ler a imagem: {e}")
    exit()

if img.ndim == 3:
    A = img[:, :, 0]
    print(f"Canal A extraído (primeiro canal): Dimensões {A.shape}")
elif img.ndim == 2:
    A = img
    print("Canal A é a própria IMG (Imagem 2D em tons de cinza).")
else:
    print("Formato de imagem inesperado. Saindo.")
    exit()



fig, axes = plt.subplots(1, 4, figsize=(18, 5))
fig.suptitle(f'Visualização de {nome_do_arquivo} e seu Canal A com Mapas de Cores', fontsize=16)

axes[0].imshow(img)
axes[0].set_title('1. Imagem Original (img)')
axes[0].axis('off')

axes[1].imshow(A)
axes[1].set_title('2. Canal A (Padrão/Viridis)')
axes[1].axis('off')


axes[2].imshow(A, cmap="hot")
axes[2].set_title('3. Canal A (cmap="hot")')
axes[2].axis('off')


axes[3].imshow(A, cmap="nipy_spectral")
axes[3].set_title('4. Canal A (cmap="nipy_spectral")')
axes[3].axis('off')


for i in range(1, 4):
    fig.colorbar(axes[i].images[0], ax=axes[i], orientation='vertical', fraction=0.046, pad=0.04)

plt.tight_layout(rect=[0, 0.03, 1, 0.95]) 
plt.show() 