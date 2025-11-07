'''

    pip install opencv-python
    

    El método de Otsu se usa para hacer binarización automática de imágenes en escala de grises: encuentra un umbral óptimo 
    que separa los píxeles en dos grupos (fondo y objeto) maximizando la varianza entre clases.
    

    ¿Qué hace Otsu?

        Otsu busca automáticamente un umbral que minimice la varianza intra-clase (o equivalentemente maximice la varianza entre clases) 
        en el histograma de niveles de gris. Es muy útil para segmentar una imagen en fondo / primer plano sin fijar el umbral a mano.


    El método de Otsu es un algoritmo de umbralización automática de imágenes muy usado en procesamiento de imágenes y visión por computadora. Su propósito principal es separar un objeto del fondo sin necesidad de fijar un valor de umbral manualmente.

            🔹 Cómo funciona

            Analiza el histograma de la imagen (frecuencia de cada nivel de gris).

            Busca el umbral óptimo que minimice la varianza intra-clase (la variación dentro de los grupos “fondo” y “objeto”) o, equivalente, que maximice la varianza entre clases.

            Divide la imagen en dos clases:

            Píxeles por debajo del umbral → fondo

            Píxeles por encima del umbral → objeto

            🔹 Ventajas

            No requiere fijar un valor manual.

            Funciona bien cuando la imagen es bimodal (dos picos en el histograma: fondo y objeto).

            Rápido y fácil de implementar con librerías como OpenCV o scikit-image.

            🔹 Limitaciones

            No funciona bien si la imagen tiene iluminación desigual o histogramas muy solapados.

            Para imágenes con más de dos clases, se requieren variantes como multi-Otsu.

'''


import cv2
import numpy as np
import matplotlib.pyplot as plt
from skimage import io
from skimage.color import rgb2gray
from skimage.filters import threshold_otsu

# Ruta de la imagen (ajusta)
img_path = "C:\\Users\\marco\\OneDrive\\Desktop\\Gustav\\image\\Lena-original-gray.png"

# --- Leer imagen (skimage -> rango [0,1]) y convertir a uint8 si hace falta
img = io.imread(img_path)

# Si la imagen tiene 3 canales, pasar a gris
if img.ndim == 3:
    gray = (rgb2gray(img) * 255).astype(np.uint8)
else:
    # ya es gris; garantizar tipo uint8
    gray = (img * 255).astype(np.uint8) if img.max() <= 1.0 else img.astype(np.uint8)

# --- Método Otsu con skimage
otsu_thresh = threshold_otsu(gray)
binary = gray > otsu_thresh  # boolean array

# --- (Alternativa) Otsu con OpenCV (devuelve umbral y la imagen binaria)
# ret, binary_cv = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
# binary_cv_bool = (binary_cv == 255)

# --- Mostrar: original, histograma con umbral, imagen binaria
plt.figure(figsize=(12,4))

plt.subplot(1,3,1)
plt.imshow(gray, cmap='gray')
plt.title("Imagen gris")
plt.axis('off')

plt.subplot(1,3,2)
plt.hist(gray.ravel(), bins=256)
plt.axvline(otsu_thresh, color='red', linestyle='--', label=f'Otsu = {otsu_thresh:.2f}')
plt.title("Histograma de intensidades")
plt.xlabel("Nivel de gris")
plt.legend()

plt.subplot(1,3,3)
plt.imshow(binary, cmap='gray')
plt.title("Resultado binario (Otsu)")
plt.axis('off')

plt.tight_layout()
plt.show()

print("Umbral Otsu (skimage):", otsu_thresh)
