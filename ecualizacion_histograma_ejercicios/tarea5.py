'''
    EXPLICACIÓN:

        Se carga una imagen en escala de grises.

        Se aplica ecualización de histograma.

        Se calculan métricas antes y después:

        Varianza: más grande en la ecualizada si ganó contraste.

        Entropía: mayor entropía indica que hay más “información” en la distribución de intensidades.

        Se imprimen en consola y se muestran las imágenes para comparación.


'''

import cv2
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import entropy

# Función para calcular métricas
def calcular_metricas(img):
    # Histograma normalizado
    hist = cv2.calcHist([img], [0], None, [256], [0,256])
    hist = hist.ravel() / hist.sum()

    # Intensidades
    intensidades = np.arange(256)

    # Media y varianza
    media = np.sum(intensidades * hist)
    varianza = np.sum(((intensidades - media) ** 2) * hist)

    # Entropía Shannon
    entropia = entropy(hist + 1e-7, base=2)  # se suma 1e-7 para evitar log(0)

    return varianza, entropia

# Cargar imagen en escala de grises
img = cv2.imread("camello.png", cv2.IMREAD_GRAYSCALE)

# Ecualizar
ecualizada = cv2.equalizeHist(img)

# Calcular métricas antes y después
var_orig, entrop_orig = calcular_metricas(img)
var_eq, entrop_eq = calcular_metricas(ecualizada)

# Mostrar resultados
print("📊 Métricas de Contraste y Entropía")
print(f"Original   -> Varianza: {var_orig:.2f}, Entropía: {entrop_orig:.2f}")
print(f"Ecualizada -> Varianza: {var_eq:.2f}, Entropía: {entrop_eq:.2f}")

# Mostrar imágenes
plt.figure(figsize=(10,5))

plt.subplot(1,2,1)
plt.imshow(img, cmap="gray")
plt.title("Imagen Original")
plt.axis("off")

plt.subplot(1,2,2)
plt.imshow(ecualizada, cmap="gray")
plt.title("Imagen Ecualizada")
plt.axis("off")

plt.show()
