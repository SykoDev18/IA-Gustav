'''
    Explicación rápida:

        El código lee la imagen con OpenCV.

        Se crea una nueva imagen más grande, vacía.

        Por cada píxel en la original, se replica en un bloque cuadrado de escala × escala píxeles en la imagen ampliada 
        (esto es vecino más cercano implementado manualmente).

        Se muestra la original y la ampliada.


        Original (3x3)              Ampliada (6x6 con replicación)

            A B C                       A A B B C C
            D E F     ⟶                 A A B B C C
            G H I                       D D E E F F
                                        D D E E F F
                                        G G H H I I
                                        G G H H I I

'''

import cv2
import numpy as np

# Cargar imagen
imagen = cv2.imread("C:\\Users\\marco\\OneDrive\\Desktop\\Gustav\\image\\dog.png")   # tu imagen .png
alto, ancho, canales = imagen.shape

# Factor de escala
escala = 2  # duplicar tamaño

# Crear nueva imagen vacía con tamaño escalado
nueva_imagen = np.zeros((alto * escala, ancho * escala, canales), dtype=np.uint8)

# Recorrer píxeles y copiarlos ampliados
for y in range(alto):
    for x in range(ancho):
        pixel = imagen[y, x]  # valor BGR del píxel original
        
        # Replicar el píxel en la nueva imagen (bloque de escala x escala)
        for dy in range(escala):
            for dx in range(escala):
                nueva_imagen[y * escala + dy, x * escala + dx] = pixel

# Mostrar resultados
cv2.imshow("Original", imagen)
cv2.imshow("Ampliada", nueva_imagen)
cv2.waitKey(0)
cv2.destroyAllWindows()
