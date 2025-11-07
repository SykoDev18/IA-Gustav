import cv2
import numpy as np
import matplotlib.pyplot as plt
from skimage.morphology import skeletonize
from scipy.ndimage import distance_transform_edt

# --- 1. Cargar imagen ---
img = cv2.imread("C:\\Users\\marco\\OneDrive\\Desktop\\Gustav\\image\\grieta.jpg", cv2.IMREAD_GRAYSCALE)

# --- 2. Suavizado para reducir ruido ---
img_blur = cv2.GaussianBlur(img, (5,5), 0)

# --- 3. Binarización (Otsu) ---
_, binary = cv2.threshold(img_blur, 0, 1, cv2.THRESH_BINARY + cv2.THRESH_OTSU)

# Invertir si la grieta aparece negra sobre fondo claro
if np.mean(img[binary==1]) > np.mean(img[binary==0]):
    binary = 1 - binary

# --- 4. Verificar si se detectó algo ---
if np.sum(binary) == 0:
    print("❌ No se detectó ninguna grieta. Revisa la imagen o el preprocesado.")
else:
    # --- 5. Esqueleto de la grieta ---
    skeleton = skeletonize(binary > 0)

    # --- 6. Mapa de distancias ---
    dist_map = distance_transform_edt(binary)

    # --- 7. Grosor en cada punto del esqueleto ---
    if np.any(skeleton):
        thickness_values = dist_map[skeleton] * 2  # factor 2 = diámetro real

        mean_thickness = np.mean(thickness_values)
        max_thickness = np.max(thickness_values)
        min_thickness = np.min(thickness_values)

        # --- 8. Interpretación ---
        print("📌 Resultados del análisis de la fisura:")
        print(f"- Grosor promedio: {mean_thickness:.2f} píxeles")
        print(f"- Grosor máximo: {max_thickness:.2f} píxeles")
        print(f"- Grosor mínimo: {min_thickness:.2f} píxeles")

        if max_thickness > 10:
            print("⚠️ Atención: grieta relativamente ancha, posible riesgo estructural.")
        elif mean_thickness > 5:
            print("⚠️ Grieta de grosor moderado, conviene monitorear su evolución.")
        else:
            print("✅ Grieta fina, aparentemente superficial.")
    else:
        print("❌ No se detectó esqueleto. Posiblemente la grieta es demasiado tenue.")

    # --- 9. Visualización ---
    plt.figure(figsize=(16,4))

    plt.subplot(1,4,1)
    plt.imshow(img, cmap='gray')
    plt.title("Original")
    plt.axis('off')

    plt.subplot(1,4,2)
    plt.imshow(binary, cmap='gray')
    plt.title("Binarizada")
    plt.axis('off')

    plt.subplot(1,4,3)
    plt.imshow(skeleton, cmap='gray')
    plt.title("Esqueleto")
    plt.axis('off')

    plt.subplot(1,4,4)
    plt.imshow(dist_map, cmap='jet')
    plt.colorbar(label="Distancia al fondo")
    plt.title("Mapa de distancias")
    plt.axis('off')

    plt.tight_layout()
    plt.show()
