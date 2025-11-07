'''
	Pasos principales:

			Preprocesado

			Convertir a escala de grises.

			Binarizar (umbral fijo, Otsu, o adaptativo).

			Limpieza

			Eliminar ruido (mediante filtros morfológicos: apertura/cierre).

			Esqueleto

			Reducir la línea a su forma de "sólo un píxel de grosor".

			Usamos skimage.morphology.skeletonize.

			Distancia al esqueleto

			Se calcula un mapa de distancias euclídeas desde el fondo a cada píxel blanco (scipy.ndimage.distance_transform_edt).

			Sobre el esqueleto, cada píxel tiene un valor que representa la "mitad del grosor" local de la línea.

			Cálculo del grosor

			Grosor en cada punto = 2 * distancia_en_el_esqueleto.

			Puedes calcular un promedio o el máximo según tu necesidad.

	Interpretación:

			El grosor medio indica cuán gruesa es la línea en general.

			El grosor máximo te dice el punto donde la línea es más ancha.

			Si la línea es perfectamente uniforme, ambos valores serán muy cercanos.
'''

import cv2
import numpy as np
import matplotlib.pyplot as plt
from skimage.morphology import skeletonize
from scipy.ndimage import distance_transform_edt

# --- Cargar imagen ---
img = cv2.imread("C:\\Users\\marco\\OneDrive\\Desktop\\Gustav\\image\\grieta.jpg", cv2.IMREAD_GRAYSCALE)

# --- Umbralización (Otsu) ---
_, binary = cv2.threshold(img, 0, 1, cv2.THRESH_BINARY + cv2.THRESH_OTSU)

# --- Esqueleto (skimage usa booleano) ---
skeleton = skeletonize(binary > 0)

# --- Distancia desde cada píxel del fondo ---
dist_map = distance_transform_edt(binary)

# --- Extraer valores de distancia SOLO en esqueleto ---
thickness_values = dist_map[skeleton] * 2  # factor 2 = diámetro

# --- Calcular grosor medio y máximo ---
mean_thickness = np.mean(thickness_values)
max_thickness = np.max(thickness_values)

print(f"Grosor medio: {mean_thickness:.2f} píxeles")
print(f"Grosor máximo: {max_thickness:.2f} píxeles")

# --- Mostrar resultados ---
plt.figure(figsize=(12,4))

plt.subplot(1,3,1)
plt.imshow(img, cmap='gray')
plt.title("Imagen original")
plt.axis('off')

plt.subplot(1,3,2)
plt.imshow(skeleton, cmap='gray')
plt.title("Esqueleto")
plt.axis('off')

plt.subplot(1,3,3)
plt.imshow(dist_map, cmap='jet')
plt.colorbar(label="Distancia")
plt.title("Mapa de distancias")
plt.axis('off')

plt.tight_layout()
plt.show()
