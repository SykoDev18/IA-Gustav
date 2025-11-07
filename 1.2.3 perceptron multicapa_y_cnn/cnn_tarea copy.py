import tensorflow as tf
from tensorflow.keras import layers, models
from tensorflow.keras.preprocessing import image
import matplotlib.pyplot as plt
import numpy as np
from sklearn.metrics import roc_curve, auc
from sklearn.preprocessing import label_binarize
import os
import kagglehub

#Datasets que funcionan con esto
#kagglehub.dataset_download("muratkokludataset/rice-image-dataset")
#kagglehub.dataset_download("jehanbhathena/weather-dataset")
#

# ------------------------------
# 1. Función para cargar dataset desde directorio
# ------------------------------
def cargar_dataset(path, img_size=(28,28), batch_size=32):
    """
    Carga un dataset desde un directorio con subcarpetas por clase.
    Retorna: train_ds, val_ds, class_names
    """
    train_ds = tf.keras.utils.image_dataset_from_directory(
        path,
        validation_split=0.2,
        subset="training",
        seed=123,
        image_size=img_size,
        color_mode="grayscale",
        batch_size=batch_size
    )

    val_ds = tf.keras.utils.image_dataset_from_directory(
        path,
        validation_split=0.2,
        subset="validation",
        seed=123,
        image_size=img_size,
        color_mode="grayscale",
        batch_size=batch_size
    )

    # ✅ Guardamos las clases ANTES de aplicar .map()
    class_names = train_ds.class_names

    # Normalización
    normalization_layer = layers.Rescaling(1./255)
    train_ds = train_ds.map(lambda x, y: (normalization_layer(x), y))
    val_ds = val_ds.map(lambda x, y: (normalization_layer(x), y))

    return train_ds, val_ds, class_names


# ------------------------------
# 2. Definir modelo CNN genérico
# ------------------------------
def crear_modelo(num_clases, input_shape=(28,28,1)):
    model = models.Sequential([
        layers.Conv2D(32, (3,3), activation='relu', input_shape=input_shape),
        layers.MaxPooling2D((2,2)),
        layers.Conv2D(64, (3,3), activation='relu'),
        layers.MaxPooling2D((2,2)),
        layers.Flatten(),
        layers.Dense(64, activation='relu'),
        layers.Dense(num_clases, activation='softmax')
    ])

    model.compile(optimizer='adam',
                  loss='sparse_categorical_crossentropy',
                  metrics=['accuracy'])
    return model

# ------------------------------
# 3. Entrenar modelo con cualquier dataset
# ------------------------------
# Cambia esta ruta por tu dataset
dataset_path = "C:\\Users\\marco\\OneDrive\\Desktop\\Gustav\\Data\\Rice_Image_Dataset"  # Cambia a la nueva carpeta

train_ds, val_ds, class_names = cargar_dataset(dataset_path, img_size=(28,28))
print("Clases detectadas:", class_names)

model = crear_modelo(num_clases=len(class_names))

history = model.fit(train_ds, validation_data=val_ds, epochs=20, verbose=2)

# Guardar modelo
model.save("cnn_custom.h5")
print("✅ Modelo guardado en 'cnn_custom.h5'")

# ------------------------------
# 4. Graficar precisión y pérdida
# ------------------------------
plt.figure(figsize=(12,5))
plt.subplot(1,2,1)
plt.plot(history.history['accuracy'], label='Entrenamiento')
plt.plot(history.history['val_accuracy'], label='Validación')
plt.title("Curva de Precisión")
plt.xlabel("Época")
plt.ylabel("Precisión")
plt.legend()

plt.subplot(1,2,2)
plt.plot(history.history['loss'], label='Entrenamiento')
plt.plot(history.history['val_loss'], label='Validación')
plt.title("Curva de Pérdida")
plt.xlabel("Época")
plt.ylabel("Pérdida")
plt.legend()
plt.show()

# ------------------------------
# 5. Función para predecir nueva imagen
# ------------------------------
def predecir_imagen(ruta_imagen, modelo_path="cnn_custom.h5", img_size=(28,28), class_names=None):
    modelo = tf.keras.models.load_model(modelo_path)

    img = image.load_img(ruta_imagen, color_mode="grayscale", target_size=img_size)
    img_array = image.img_to_array(img) / 255.0
    img_array = np.expand_dims(img_array, axis=0)

    prediccion = modelo.predict(img_array)
    clase_idx = np.argmax(prediccion)
    clase = class_names[clase_idx] if class_names else clase_idx

    plt.imshow(img, cmap="gray")
    plt.title(f"Predicción: {clase}")
    plt.axis("off")
    plt.show()

    return clase

# ------------------------------
# 6. Ejemplo de uso
# ------------------------------
resultado = predecir_imagen("images/number_two.png", class_names=class_names)
print("El modelo predice que es:", resultado)
