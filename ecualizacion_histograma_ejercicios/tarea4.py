import cv2
import matplotlib.pyplot as plt

# Cargar imagen en escala de grises
img = cv2.imread("camello.png", cv2.IMREAD_GRAYSCALE)

# Ecualización de histograma normal
eq_hist = cv2.equalizeHist(img)

# Ecualización adaptativa CLAHE
clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8,8))
clahe_img = clahe.apply(img)

# Mostrar resultados
plt.figure(figsize=(12,6))

plt.subplot(1,3,1)
plt.imshow(img, cmap='gray')
plt.title("Imagen Original")
plt.axis("off")

plt.subplot(1,3,2)
plt.imshow(eq_hist, cmap='gray')
plt.title("Ecualización Global")
plt.axis("off")

plt.subplot(1,3,3)
plt.imshow(clahe_img, cmap='gray')
plt.title("CLAHE (Adaptativa)")
plt.axis("off")

plt.show()
