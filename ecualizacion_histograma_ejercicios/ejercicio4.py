'''
	🔹 Ejercicio 4: Comparar imágenes RGB con histogramas por canal

		Objetivo: Ver cómo se distribuyen los colores en imágenes sobre/subexpuestas.
'''
import cv2
import matplotlib.pyplot as plt

# Cargar imagen en color (BGR en OpenCV)
img = cv2.imread("C:\\Users\\marco\\OneDrive\\Desktop\\Gustav\\image\\payaso.png", cv2.IMREAD_COLOR)

# Crear imagen sobreexpuesta
sobreexpuesta = cv2.convertScaleAbs(img, alpha=1, beta=80)  # más clara

# Crear figura
plt.figure(figsize=(12,5))

# Subplot 1: Imagen sobreexpuesta
plt.subplot(1,2,1)
# Convertir de BGR (OpenCV) a RGB (Matplotlib)
plt.imshow(cv2.cvtColor(sobreexpuesta, cv2.COLOR_BGR2RGB))
plt.title("Imagen Sobreexpuesta")
plt.axis("off")

# Subplot 2: Histograma por canales
plt.subplot(1,2,2)
color = ('b', 'g', 'r')
for i, col in enumerate(color):
    hist_color = cv2.calcHist([sobreexpuesta], [i], None, [256], [0,256])
    plt.plot(hist_color, color=col)

plt.title("Histograma por canales")
plt.xlabel("Intensidad")
plt.ylabel("Frecuencia")

plt.tight_layout()
plt.show()
