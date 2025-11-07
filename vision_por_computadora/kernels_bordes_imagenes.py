'''
    Explicación

        Sobel X → detecta bordes verticales.

        Sobel Y → detecta bordes horizontales.

        Laplaciano → detecta bordes en todas direcciones.

        Canny → es un método más avanzado: incluye suavizado, gradiente, supresión de no-máximos y umbralización con histéresis.
'''
import cv2
import numpy as np
import matplotlib.pyplot as plt

# --- Cargar imagen ---
img = cv2.imread("image/camello.jpg", cv2.IMREAD_GRAYSCALE)

# --- Definir kernels para detección de bordes ---
# Filtro Sobel en X
kernel_sobelx = np.array([[-1, 0, 1],
                          [-2, 0, 2],
                          [-1, 0, 1]])

# Filtro Sobel en Y
kernel_sobely = np.array([[-1, -2, -1],
                          [0,  0,  0],
                          [1,  2,  1]])

# Filtro Laplaciano
kernel_laplacian = np.array([[0,  1, 0],
                             [1, -4, 1],
                             [0,  1, 0]])

# --- Aplicar convoluciones ---
sobelx = cv2.filter2D(img, -1, kernel_sobelx)
sobely = cv2.filter2D(img, -1, kernel_sobely)
laplacian = cv2.filter2D(img, -1, kernel_laplacian)

# --- Detección de bordes con Canny ---
edges_canny = cv2.Canny(img, 100, 200)

# --- Mostrar resultados con subplots ---
fig, axs = plt.subplots(2, 3, figsize=(12, 8))

axs[0, 0].imshow(img, cmap='gray')
axs[0, 0].set_title("Imagen Original")
axs[0, 0].axis("off")

axs[0, 1].imshow(sobelx, cmap='gray')
axs[0, 1].set_title("Sobel X")
axs[0, 1].axis("off")

axs[0, 2].imshow(sobely, cmap='gray')
axs[0, 2].set_title("Sobel Y")
axs[0, 2].axis("off")

axs[1, 0].imshow(laplacian, cmap='gray')
axs[1, 0].set_title("Laplaciano")
axs[1, 0].axis("off")

axs[1, 1].imshow(edges_canny, cmap='gray')
axs[1, 1].set_title("Canny")
axs[1, 1].axis("off")

# El último subplot vacío
axs[1, 2].axis("off")

plt.tight_layout()
plt.show()

