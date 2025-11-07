'''
    Instrucciones paso a paso:

        Cargar la imagen en escala de grises.

        Checa su histograma original para observar la distribución de los niveles de intensidad.

        Reducir el contraste

        Aplica una transformación lineal que comprima los valores de intensidad (por ejemplo, multiplicando la imagen por un factor < 1).

        Vuelve a graficar el histograma y observa cómo se concentra en un rango más pequeño.

        Aumentar el contraste

        Aplica ecualización del histograma (cv2.equalizeHist) para expandir los niveles de gris.

        Checa nuevamente el histograma y observa cómo se distribuye más uniformemente.

        Comparar resultados

        Muestra en una misma figura:

        Imagen original y su histograma.

        Imagen con contraste reducido y su histograma.

        Imagen con contraste aumentado y su histograma.

        
    REFLEXION:

        ¿Qué pasa con la distribución de intensidades cuando reduces el contraste?

        ¿Cómo cambia el histograma cuando aumentas el contraste con ecualización?

        ¿En qué casos conviene aplicar cada técnica?
'''

import cv2
import numpy as np
import matplotlib.pyplot as plt

# 1. Cargar imagen en escala de grises
img = cv2.imread('C:\\Users\\marco\\OneDrive\\Desktop\\Gustav\\image\\Lena-original-gray.png', 0)

# 2. Reducir contraste (factor 0.5)
img_reducida = cv2.convertScaleAbs(img, alpha=0.5, beta=0)

# Guardar la imagen reducida en formato PNG
cv2.imwrite("imagen_reducida.png", img_reducida)

# 3. Aumentar contraste (ecualización del histograma)
img_aumentada = cv2.equalizeHist(img)

# 4. Crear figura con subplots
fig, axes = plt.subplots(3, 2, figsize=(10, 12))

# Imagen original
axes[0,0].imshow(img, cmap='gray')
axes[0,0].set_title("Imagen Original")
axes[0,0].axis("off")

# Histograma original
axes[0,1].hist(img.ravel(), 256, [0,256])
axes[0,1].set_title("Histograma Original")

# Imagen contraste reducido
axes[1,0].imshow(img_reducida, cmap='gray')
axes[1,0].set_title("Contraste Reducido")
axes[1,0].axis("off")

# Histograma reducido
axes[1,1].hist(img_reducida.ravel(), 256, [0,256])
axes[1,1].set_title("Histograma Contraste Reducido")

# Imagen contraste aumentado
axes[2,0].imshow(img_aumentada, cmap='gray')
axes[2,0].set_title("Contraste Aumentado (Ecualización)")
axes[2,0].axis("off")

# Histograma aumentado
axes[2,1].hist(img_aumentada.ravel(), 256, [0,256])
axes[2,1].set_title("Histograma Contraste Aumentado")

plt.tight_layout()
plt.show()
