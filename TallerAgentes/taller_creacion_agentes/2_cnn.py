'''
    IMPORTANTE:
    Al parecer el modelo tiene un sobreajuste, es decir memoriza los datos de aprendizaje, 
    la curva de perdida lo muestra, cuando le pongo un ejemplo que no conoce, lo clasifica bien.
    El escenario ideal, sería cargarlo el modelo entrenado, con los hiperparámetros que tiene,
    y hacer muchas pruebas con diversos numeros escritos a mano. 

    
    NOTA:
    El modelo usa el optimizador de Adam:
    Adam frente al Descenso Gradiente Estocástico (SGD): Aunque el SGD es un algoritmo de optimización fundamental,
    utiliza una tasa de aprendizaje constante que se aplica a todas las actualizaciones de los parámetros. Esto puede 
    hacer que su convergencia sea lenta o que se atasque en "valles" subóptimos de la función de pérdida. Adam, 
    con sus tasas de aprendizaje adaptativas, suele navegar por el paisaje de pérdidas de forma más eficiente y 
    converge mucho más rápido. Sin embargo, algunas investigaciones sugieren que los modelos entrenados con SGD 
    pueden generalizar ligeramente mejor y evitar el sobreajuste de forma más eficaz en determinados escenarios. 
    La elección suele requerir pruebas empíricas, como se explica en las guías sobre consejos para el entrenamiento 
    de modelos.
    
    * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * *
    Adam es un optimizador adaptativo que mejora el rendimiento y la velocidad de convergencia al ajustar dinámicamente 
    las tasas de aprendizaje para cada parámetro, mientras que el Gradiente Descendente (GD) utiliza una tasa de aprendizaje fija. 
    Adam incorpora un concepto de "momentum" (momento) para acelerar el descenso en direcciones consistentes y reducir la 
    inestabilidad, adaptándose mejor a terrenos de optimización complejos y ruidosos en comparación con el GD. 
    Sin embargo, el mejor optimizador depende del problema específico, la red y los datos, ya que el 
    GD puede generalizar mejor en ciertas tareas como la clasificación de imágenes. 
    * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * *


     RED NEURONAL PARA CLASIFICAR IMAGENES DE NUMEROS ESCRITOS A MANO

     Explicación de las capas:

     Conv2D(32, (3,3), activation='relu', input_shape=(28,28,1))

            Es una capa convolucional con 32 filtros de tamaño 3x3.

            Detecta patrones locales en imágenes (bordes, esquinas, texturas).

            input_shape=(28,28,1) → la entrada son imágenes de 28x28 píxeles en escala de grises (el 1 es porque es monocanal).

con 64 filtros, más profunda.

            Extrae características más complejas a partir de lo aprendido en la primera convolución.

            MaxPooling2D((2,2))

            De nuevo reduce el tamaño espacial para evitar sobreajuste y disminuir el cómputo.

        Flatten()

            Convierte la salida 2D de las convoluciones en un vector 1D.

            Es necesario para conectar con las capas densas.

        Dense(64, activation='relu')

            Una capa totalmente conectada con 64 neuronas.

            Aprende combinaciones no lineales de las características extraídas por las convoluciones.

        Dense(10, activation='softmax')

            Capa de salida con 10 neuronas (porque hay 10 clases, típico en MNIST).

            softmax da como salida una distribución de probabilidades sobre las clases.



     
'''

import tensorflow as tf
from tensorflow.keras import datasets, layers, models
from tensorflow.keras.preprocessing import image
import matplotlib.pyplot as plt
import numpy as np
from sklearn.metrics import roc_curve, auc
from sklearn.preprocessing import label_binarize

# ------------------------------
# 1. Cargar dataset MNIST
# ------------------------------
(x_train, y_train), (x_test, y_test) = datasets.mnist.load_data()

x_train = x_train.astype("float32") / 255.0
x_test = x_test.astype("float32") / 255.0

x_train = x_train[..., tf.newaxis]  # (28,28,1)
x_test = x_test[..., tf.newaxis]

# ------------------------------
# 2. Definir modelo CNN
# ------------------------------
model = models.Sequential([
    layers.Conv2D(32, (3,3), activation='relu', input_shape=(28,28,1)),
    layers.MaxPooling2D((2,2)),
    layers.Conv2D(64, (3,3), activation='relu'),
    layers.MaxPooling2D((2,2)),
    layers.Flatten(),
    layers.Dense(64, activation='relu'),
    layers.Dense(10, activation='softmax')
])

model.compile(optimizer='adam',
              loss='sparse_categorical_crossentropy',
              metrics=['accuracy'])

# ------------------------------
# 3. Entrenar modelo
# ------------------------------
history = model.fit(x_train, y_train, epochs=20, validation_split=0.1, verbose=2)

# Evaluar en test
test_loss, test_acc = model.evaluate(x_test, y_test, verbose=2)
print(f"Exactitud en test: {test_acc:.4f}")

# ------------------------------
# 4. Guardar modelo
# ------------------------------
model.save("cnn_mnist.h5")
print("✅ Modelo guardado en 'cnn_mnist.h5'")

# ------------------------------
# 5. Graficar precisión y pérdida
# ------------------------------
plt.figure(figsize=(12,5))

# Precisión
plt.subplot(1,2,1)
plt.plot(history.history['accuracy'], label='Entrenamiento')
plt.plot(history.history['val_accuracy'], label='Validación')
plt.title("Curva de Precisión")
plt.xlabel("Época")
plt.ylabel("Precisión")
plt.legend()

# Pérdida
plt.subplot(1,2,2)
plt.plot(history.history['loss'], label='Entrenamiento')
plt.plot(history.history['val_loss'], label='Validación')
plt.title("Curva de Pérdida")
plt.xlabel("Época")
plt.ylabel("Pérdida")
plt.legend()

plt.show()

# ------------------------------
# 6. Curva ROC y AUC
# ------------------------------
# Predecir probabilidades para el set de prueba
y_score = model.predict(x_test)

# Binarizar etiquetas (One-hot)
y_test_bin = label_binarize(y_test, classes=list(range(10)))

# Calcular ROC y AUC para una clase (ejemplo: dígito "0")
fpr, tpr, _ = roc_curve(y_test_bin[:, 0], y_score[:, 0])
roc_auc = auc(fpr, tpr)

plt.figure()
plt.plot(fpr, tpr, color='darkorange', lw=2,
         label=f"Curva ROC (área = {roc_auc:.2f})")
plt.plot([0,1], [0,1], color="navy", lw=2, linestyle="--")
plt.xlabel("Tasa de Falsos Positivos (FPR)")
plt.ylabel("Tasa de Verdaderos Positivos (TPR)")
plt.title("Curva ROC para la clase 0")
plt.legend(loc="lower right")
plt.show()

# ------------------------------
# 7. Función para cargar y predecir nueva imagen
# ------------------------------
def predecir_imagen(ruta_imagen, modelo_path="cnn_mnist.h5"):
    # Cargar modelo entrenado
    modelo = tf.keras.models.load_model(modelo_path)
    
    # Cargar imagen en escala de grises y tamaño 28x28
    img = image.load_img(ruta_imagen, color_mode="grayscale", target_size=(28,28))
    
    # Convertir a array numpy
    img_array = image.img_to_array(img) / 255.0
    
    # Expandir dimensiones a (1,28,28,1)
    img_array = np.expand_dims(img_array, axis=0)
    
    # Hacer predicción
    prediccion = modelo.predict(img_array)
    clase = np.argmax(prediccion)
    
    # Mostrar la imagen y el resultado
    plt.imshow(img, cmap="gray")
    plt.title(f"Predicción: {clase}")
    plt.axis("off")
    plt.show()
    
    return clase

# ------------------------------
# 8. Ejemplo de uso:
# ------------------------------
# resultado = predecir_imagen("C:\Users\marco\OneDrive\Desktop\Gustav\TallerAgentes\dos.png")
# print("El modelo predice que es:", resultado)

resultado = predecir_imagen("C:\\Users\\marco\\OneDrive\\Desktop\\Gustav\\TallerAgentes\\images\\number_two.png")
print("El modelo predice que es:", resultado)
