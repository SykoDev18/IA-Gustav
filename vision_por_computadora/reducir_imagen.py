'''
    🔹 Ejercicios de redimensionamiento de imágenes
            📝 Ejercicio 1 – Reducción y ampliación básica

            Carga una imagen (ej. Lena).

            Redúcela a la mitad de su tamaño.

            Auméntala al doble de su tamaño.

            Pregunta: ¿qué diferencias notas en la nitidez entre reducción y ampliación?

            import cv2

            img = cv2.imread("lena.jpg")

            # Reducir al 50%
            img_small = cv2.resize(img, None, fx=0.5, fy=0.5, interpolation=cv2.INTER_AREA)

            # Aumentar al 200%
            img_large = cv2.resize(img, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC)

            cv2.imshow("Original", img)
            cv2.imshow("Reducida", img_small)
            cv2.imshow("Ampliada", img_large)
            cv2.waitKey(0)
            cv2.destroyAllWindows()

            📝 Ejercicio 2 – Comparar métodos de interpolación

            Redimensiona la misma imagen al 300% usando:

            cv2.INTER_NEAREST (vecino más cercano).

            cv2.INTER_LINEAR (bilineal).

            cv2.INTER_CUBIC (bicúbico).

            Pregunta: ¿qué método conserva mejor los bordes? ¿cuál produce más suavidad?

            📝 Ejercicio 3 – Crear miniaturas (thumbnails)

            Genera una versión de 100×100 píxeles de la imagen.

            Guárdala como un archivo .jpg.

            Pregunta: ¿qué aplicaciones tendría este proceso en sitios web o bases de datos de imágenes?

            📝 Ejercicio 4 – Redimensionar a un tamaño fijo

            Convierte cualquier imagen a un tamaño fijo de 224×224 píxeles.

            Este tamaño es muy usado en redes neuronales convolucionales (ej. modelos preentrenados como VGG o ResNet).

            Pregunta: ¿qué pasaría si el aspecto (proporciones) no se respeta?

            📝 Ejercicio 5 – Redimensionamiento progresivo

            Reduce la imagen de forma iterativa: primero al 75%, luego al 50%, luego al 25%.

            Observa cómo se pierden detalles progresivamente.

            Pregunta: ¿en qué casos es útil hacer reducciones progresivas y no de golpe?
'''

import cv2
import numpy as np

# Cargar imagen
imagen = cv2.imread("C:\\Users\\marco\\OneDrive\\Desktop\\Gustav\\image\\dog.png")

# Factores de reducción
factor_x = 2  # reducir a la mitad en ancho
factor_y = 2  # reducir a la mitad en alto

# Tamaño original
alto, ancho, canales = imagen.shape

# Nuevo tamaño
nuevo_alto = alto // factor_y
nuevo_ancho = ancho // factor_x

# Crear matriz vacía para la imagen reducida
imagen_min = np.zeros((nuevo_alto, nuevo_ancho, canales), dtype=np.uint8)

# Recorrer matriz saltando píxeles
for i in range(nuevo_alto):
    for j in range(nuevo_ancho):
        imagen_min[i, j] = imagen[i * factor_y, j * factor_x]

# Mostrar resultados
cv2.imshow("Original", imagen)
cv2.imshow("Reducida", imagen_min)
cv2.waitKey(0)
cv2.destroyAllWindows()
