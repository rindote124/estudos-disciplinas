import cv2
import numpy as np
import matplotlib.pyplot as plt

#kernel é uma matriz q se move pelos pixels da imagem e faz o chaamdo convolucao 
#convolucao é o processo de aplicar algum filtro ou mudanca na imagem 

def suavizacao_hv(img):
    img = img.astype(np.float32) #converte imagem para dado tipo float32 

    kernel = np.array([[0, 1, 0],
                       [1, 4, 1],
                       [0, 1, 0]], dtype=np.float32)

    kernel = kernel / kernel.sum()  # normalização evita escurecer

    return cv2.filter2D(img, -1, kernel) #funcao opencv que aplica o filtro de convolucao 

def suavizacao_3x3(img):
    img = img.astype(np.float32)

    kernel = np.ones((3, 3), dtype=np.float32) / 9.0 #array de ums
    return cv2.filter2D(img, -1, kernel)

def repetir(filtro, img, n):
    out = img.astype(np.float32)
    for _ in range(n):
        out = filtro(out)
    return np.clip(out, 0, 255).astype(np.uint8)

path = "/content/concrete.jpg"   
img = cv2.imread(path, cv2.IMREAD_GRAYSCALE) #carrega a imagem 

hv5 = repetir(suavizacao_hv, img, 5)
diag5 = repetir(suavizacao_3x3, img, 5)

plt.figure(figsize=(15,5))

plt.subplot(1,3,1)
plt.title("Imagem Original (Cinza)")
plt.imshow(img, cmap="gray")
plt.axis("off")

plt.subplot(1,3,2)
plt.title("Suavização H/V (5 repetições)")
plt.imshow(hv5, cmap="gray")
plt.axis("off")

plt.subplot(1,3,3)
plt.title("Suavização 3x3 com diagonais (5 repetições)")
plt.imshow(diag5, cmap="gray")
plt.axis("off")

plt.show()
