import numpy as np
import cv2
import matplotlib.pyplot as plt

def ruido_sal_pimienta(img, prob=0.02):
    """
    Agrega ruido sal y pimienta a una imagen.
    :param img: Imagen en formato NumPy (grises o RGB).
    :param prob: Proporción de píxeles con ruido.
    :return: Imagen con ruido.
    """
    salida = np.copy(img)
    # Máscara aleatoria
    rnd = np.random.rand(*img.shape[:2])

    # Pimienta (negro)
    salida[rnd < prob/2] = 0
    
    # Sal (blanco)
    if len(img.shape) == 2:  # imagen en escala de grises
        salida[rnd > 1 - prob/2] = 255
    else:  # imagen RGB
        salida[rnd > 1 - prob/2] = [255, 255, 255]

    return salida

# Ejemplo de uso
img = cv2.imread("C:\\Users\\marco\\OneDrive\\Desktop\\Gustav\\image\\camello.jpg")  # Cargar imagen
img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)  # Convertir a RGB para matplotlib

ruido = ruido_sal_pimienta(img, prob=0.05)

plt.subplot(1,2,1)
plt.title("Original")
plt.imshow(img)
plt.axis("off")

plt.subplot(1,2,2)
plt.title("Con ruido sal y pimienta")
plt.imshow(ruido)
plt.axis("off")

plt.show()