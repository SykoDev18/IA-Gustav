'''
    Explicación de los filtros usados

        Promedio (Mean Filter)

        Kernel de tamaño 3x3 o 5x5.

        Suaviza la imagen promediando los píxeles vecinos.

        Gaussiano

        Suavizado ponderado, más natural que el promedio.

        Los píxeles cercanos al centro tienen más peso.

        Mediana

        Reemplaza cada píxel con la mediana de sus vecinos.

        Muy útil para eliminar ruido tipo “sal y pimienta”.

    
        ===================================

        Promedio (Mean Filter):

        np.ones((3,3))/9 crea un kernel 3x3 donde todos los valores son iguales (1/9).

        Al aplicar este kernel, cada píxel se reemplaza por el promedio de sus vecinos.

        Gaussiano:

        cv2.GaussianBlur(img, (3,3), 0) aplica un filtro Gaussiano de tamaño 3x3.

        Suaviza la imagen ponderando más los píxeles cercanos al centro.

        Mediana:

        cv2.medianBlur(img, 3) reemplaza cada píxel por la mediana de sus vecinos 3x3.


        ============================================================================================

        🔹 Ejercicios con kernels de suavizado
            📝 Ejercicio 1 – Aplicar un kernel de promedio

            Carga la imagen de Lena o cualquier otra.

            Aplica un kernel de 3x3 y de 7x7 usando cv2.filter2D.

            Pregunta: ¿Qué diferencia notas en la nitidez de la imagen?

            📝 Ejercicio 2 – Comparar ruido con diferentes filtros

            Agrega ruido sal y pimienta a una imagen (puedes generarlo aleatoriamente con numpy).

            Aplica:

            Filtro de promedio.

            Filtro Gaussiano.

            Filtro de mediana.

            Pregunta: ¿Cuál filtro elimina mejor este tipo de ruido?

            📝 Ejercicio 3 – Comparar histogramas

            Aplica un filtro Gaussiano a una imagen.

            Obtén el histograma antes y después del filtrado.

            Pregunta: ¿cómo cambia la distribución de intensidades con el suavizado?

            📝 Ejercicio 4 – Detectar bordes después de suavizado

            Suaviza una imagen con un kernel de 5x5 promedio.

            Luego aplica un detector de bordes como Canny o Sobel.

            Pregunta: ¿qué efecto tiene el suavizado previo en los bordes detectados?

            📝 Ejercicio 5 – Crear tu propio kernel personalizado

            Define un kernel no uniforme, por ejemplo:

            kernel = np.array([[1,2,1],
                               [2,4,2],
                               [1,2,1]], np.float32) / 16


            Aplica este kernel con cv2.filter2D.

            Pregunta: ¿en qué se diferencia respecto al kernel de promedio?

            📝 Ejercicio 6 – Video en tiempo real

            Usa la cámara de tu PC con cv2.VideoCapture(0).

            Aplica en tiempo real:

            Filtro de promedio.

            Filtro Gaussiano.

            Filtro de mediana.

            Muestra los resultados en ventanas diferentes.

            Pregunta: ¿cuál es más eficiente (rápido) y cuál conserva más los detalles?🔹
              Ejercicios con kernels de suavizado
            📝 Ejercicio 1 – Aplicar un kernel de promedio

            Carga la imagen de Lena o cualquier otra.

            Aplica un kernel de 3x3 y de 7x7 usando cv2.filter2D.

            Pregunta: ¿Qué diferencia notas en la nitidez de la imagen?

            📝 Ejercicio 2 – Comparar ruido con diferentes filtros

            Agrega ruido sal y pimienta a una imagen (puedes generarlo aleatoriamente con numpy).

            Aplica:

            Filtro de promedio.

            Filtro Gaussiano.

            Filtro de mediana.

            Pregunta: ¿Cuál filtro elimina mejor este tipo de ruido?

            📝 Ejercicio 3 – Comparar histogramas

            Aplica un filtro Gaussiano a una imagen.

            Obtén el histograma antes y después del filtrado.

            Pregunta: ¿cómo cambia la distribución de intensidades con el suavizado?

            📝 Ejercicio 4 – Detectar bordes después de suavizado

            Suaviza una imagen con un kernel de 5x5 promedio.

            Luego aplica un detector de bordes como Canny o Sobel.

            Pregunta: ¿qué efecto tiene el suavizado previo en los bordes detectados?

            📝 Ejercicio 5 – Crear tu propio kernel personalizado

            Define un kernel no uniforme, por ejemplo:

            kernel = np.array([[1,2,1],
                               [2,4,2],
                               [1,2,1]], np.float32) / 16


            Aplica este kernel con cv2.filter2D.

            Pregunta: ¿en qué se diferencia respecto al kernel de promedio?

            📝 Ejercicio 6 – Video en tiempo real

            Usa la cámara de tu PC con cv2.VideoCapture(0).

            Aplica en tiempo real:

            Filtro de promedio.

            Filtro Gaussiano.

            Filtro de mediana.

            Muestra los resultados en ventanas diferentes.

            Pregunta: ¿cuál es más eficiente (rápido) y cuál conserva más los detalles?

'''

import cv2
import numpy as np
from matplotlib import pyplot as plt

# 1. Cargar imagen
img = cv2.imread("C:\\Users\\marco\\OneDrive\\Desktop\\Gustav\\image\\dog.png")
img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

# 2. Definir kernels de suavizado
kernels = {
    "Promedio 3x3": np.ones((3,3), np.float32)/9,
    "Promedio 5x5": np.ones((5,5), np.float32)/25,
    "Gaussiano 3x3": cv2.GaussianBlur(img, (3,3), 0),
    "Gaussiano 5x5": cv2.GaussianBlur(img, (5,5), 0),
    "Mediana 3": cv2.medianBlur(img, 3),
    "Mediana 5": cv2.medianBlur(img, 5)
}

# 3. Aplicar filtros de promedio manual
img_avg_3 = cv2.filter2D(img, -1, kernels["Promedio 3x3"])
img_avg_5 = cv2.filter2D(img, -1, kernels["Promedio 5x5"])

# 4. Guardar resultados en diccionario
results = {
    "Original": img_rgb,
    "Promedio 3x3": cv2.cvtColor(img_avg_3, cv2.COLOR_BGR2RGB),
    "Promedio 5x5": cv2.cvtColor(img_avg_5, cv2.COLOR_BGR2RGB),
    "Gaussiano 3x3": cv2.cvtColor(kernels["Gaussiano 3x3"], cv2.COLOR_BGR2RGB),
    "Gaussiano 5x5": cv2.cvtColor(kernels["Gaussiano 5x5"], cv2.COLOR_BGR2RGB),
    "Mediana 3": cv2.cvtColor(kernels["Mediana 3"], cv2.COLOR_BGR2RGB),
    "Mediana 5": cv2.cvtColor(kernels["Mediana 5"], cv2.COLOR_BGR2RGB)
}

# 5. Mostrar todos los resultados en subplots
plt.figure(figsize=(15,10))
for i, (name, image) in enumerate(results.items()):
    plt.subplot(2,4,i+1)
    plt.imshow(image)
    plt.title(name)
    plt.axis('off')
plt.tight_layout()
plt.show()

# 6. Guardadr imagenes suavizadas