'''
	🔹 Ejercicio 3: Corrección con ecualización de histograma

		Objetivo: Mejorar el contraste de una imagen subexpuesta.

		Actividad: Aplicar cv2.equalizeHist y comparar histogramas antes y después.
'''
import cv2
import matplotlib.pyplot as plt

# Cargar imagen en escala de grises
img = cv2.imread("C:\\Users\\marco\\OneDrive\\Desktop\\Gustav\\image\\josh-withers-eVA6Q_Ma8us-unsplash.jpg", cv2.IMREAD_GRAYSCALE)

# Crear imágenes subexpuestas y sobreexpuestas
subexpuesta = cv2.convertScaleAbs(img, alpha=1, beta=-80)  # más oscura

# Calcular histogramas
hist_sub = cv2.calcHist([subexpuesta], [0], None, [256], [0,256])

# Ecualización de histograma en imagen subexpuesta
ecualizada = cv2.equalizeHist(subexpuesta)

# Histogramas
hist_ecual = cv2.calcHist([ecualizada], [0], None, [256], [0,256])

# Comparar
plt.figure(figsize=(10,6))

plt.subplot(2,2,1)
plt.imshow(subexpuesta, cmap='gray')
plt.title("Subexpuesta")

plt.subplot(2,2,2)
plt.plot(hist_sub, color='black')
plt.title("Histograma Subexpuesta")

plt.subplot(2,2,3)
plt.imshow(ecualizada, cmap='gray')
plt.title("Ecualizada")

plt.subplot(2,2,4)
plt.plot(hist_ecual, color='black')
plt.title("Histograma Ecualizada")

plt.show()
