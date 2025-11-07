'''
	Ejercicio 2: Generar una imagen subexpuesta y sobreexpuesta

		Objetivo: Observar cómo cambia el histograma con la iluminación.

		Actividad:

		Reducir brillo (subexpuesta).

		Aumentar brillo (sobreexpuesta).

		Comparar histogramas.
'''
import cv2
import matplotlib.pyplot as plt

# Cargar imagen en escala de grises
img = cv2.imread("C:\\Users\\marco\\OneDrive\\Desktop\\Gustav\\image\\josh-withers-eVA6Q_Ma8us-unsplash.jpg", cv2.IMREAD_GRAYSCALE)

# Crear imágenes subexpuestas y sobreexpuestas
subexpuesta = cv2.convertScaleAbs(img, alpha=1, beta=-80)  # más oscura
sobreexpuesta = cv2.convertScaleAbs(img, alpha=1, beta=80) # más clara

# Calcular histogramas
hist_sub = cv2.calcHist([subexpuesta], [0], None, [256], [0,256])
hist_sobre = cv2.calcHist([sobreexpuesta], [0], None, [256], [0,256])

# Mostrar imágenes y sus histogramas
plt.figure(figsize=(12,6))

# Subexpuesta
plt.subplot(2,2,1)
plt.imshow(subexpuesta, cmap='gray')
plt.title("Imagen Subexpuesta")

plt.subplot(2,2,2)
plt.plot(hist_sub, color='black')
plt.title("Histograma Subexpuesta")

# Sobreexpuesta
plt.subplot(2,2,3)
plt.imshow(sobreexpuesta, cmap='gray')
plt.title("Imagen Sobreexpuesta")

plt.subplot(2,2,4)
plt.plot(hist_sobre, color='black')
plt.title("Histograma Sobreexpuesta")

plt.show()
