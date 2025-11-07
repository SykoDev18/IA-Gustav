'''
	Ejercicio 1: Cargar una imagen y mostrar su histograma

		Objetivo: Introducir la idea de histograma de intensidades.

		Actividad:

		Cargar una imagen en escala de grises.

		Mostrar la imagen junto con su histograma de niveles de gris
'''

import cv2
import matplotlib.pyplot as plt

# Cargar imagen en escala de grises
img = cv2.imread("C:\\Users\\marco\\OneDrive\\Desktop\\Gustav\\image\\Lena-original-gray.png", cv2.IMREAD_GRAYSCALE)

# Calcular histograma
hist = cv2.calcHist([img], [0], None, [256], [0,256])

# Mostrar imagen y histograma
plt.figure(figsize=(10,4))

plt.subplot(1,2,1)
plt.imshow(img, cmap='gray')
plt.title("Imagen original")

plt.subplot(1,2,2)
plt.plot(hist, color='black')
plt.title("Histograma")
plt.xlabel("Intensidad")
plt.ylabel("Frecuencia")

plt.show()
