'''
    Ejemplo para la clase, ya que hace un hold-out, pero la interpretación de las gráficas es lo importante, 
    con el propósito de ver entender el sobreajuste de un modelo.
    Además, tiene implementada la función: El Early Stopping, la cual es una técnica de regularización en redes neuronales que sirve para evitar el sobreajuste (overfitting) durante el entrenamiento
    
    Descenso Gradiente Estocástico (SGD), es un algoritmo de optimización fundamental,
    utiliza una tasa de aprendizaje constante que se aplica a todas las actualizaciones de los parámetros. Esto puede 
    hacer que su convergencia sea lenta o que se atasque en "valles" subóptimos de la función de pérdida. 

    NOTA: El OneHotEncoder es una herramienta de scikit-learn que sirve para convertir variables categóricas (como etiquetas de clases) 
    en un formato que la computadora pueda usar mejor en algoritmos de Machine Learning, especialmente en redes neuronales.
    

    ---- F O R M A    S I M P L E    D E L    P E R C E P T R O N    M U L T I C A P A -----


'''
import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.metrics import roc_curve, auc
from tensorflow.keras.models import Sequential, load_model
from tensorflow.keras.layers import Dense
from tensorflow.keras.optimizers import SGD
from tensorflow.keras.callbacks import EarlyStopping
from itertools import cycle

# === Cargar y preparar dataset Iris ===
iris = load_iris()
X = iris.data
y = iris.target.reshape(-1, 1)

# Escalar características
scaler = StandardScaler()
X = scaler.fit_transform(X)

# One-hot encoding de las etiquetas
encoder = OneHotEncoder(sparse_output=False)
y = encoder.fit_transform(y)

# Dividir en entrenamiento y prueba
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)

# === Crear modelo ANN (Perceptrón Multicapa simple) ===
model = Sequential()
model.add(Dense(10, input_dim=4, activation="relu"))   # capa oculta
model.add(Dense(3, activation="softmax"))              # 3 clases

model.compile(optimizer=SGD(learning_rate=0.05), 
              loss="categorical_crossentropy", 
              metrics=["accuracy"])

# Early Stopping
early_stop = EarlyStopping(monitor="val_loss", patience=15, restore_best_weights=True)

# Entrenamiento
history = model.fit(
    X_train, y_train,
    epochs=200,
    validation_split=0.2,
    callbacks=[early_stop],
    verbose=0
)

# Guardar y cargar modelo
model.save("iris_ann.h5")
loaded_model = load_model("iris_ann.h5")

# Probar un nuevo ejemplo
new_input = np.array([[5.1, 3.5, 1.4, 0.2]])  # típico de Iris-Setosa
new_input = scaler.transform(new_input)       # normalizar igual que el train
prediction = loaded_model.predict(new_input)
print("Probabilidades:", prediction[0])
print("Clase predicha:", iris.target_names[np.argmax(prediction)])

# === Graficar ===
plt.figure(figsize=(15,4))

# Curva de pérdida
plt.subplot(1,3,1)
plt.plot(history.history["loss"], label="Training Loss")
plt.plot(history.history["val_loss"], label="Validation Loss")
plt.xlabel("Épocas")
plt.ylabel("Loss")
plt.title("Curva de Pérdida (Training vs Validation)")
plt.legend()

# Curva de precisión
plt.subplot(1,3,2)
plt.plot(history.history["accuracy"], label="Training Acc")
plt.plot(history.history["val_accuracy"], label="Validation Acc")
plt.xlabel("Épocas")
plt.ylabel("Accuracy")
plt.title("Curva de Precisión (Training vs Validation)")
plt.legend()

# Curva ROC (multiclase: one-vs-rest)
y_score = loaded_model.predict(X_test)
fpr = dict()
tpr = dict()
roc_auc = dict()
n_classes = y.shape[1]

for i in range(n_classes):
    fpr[i], tpr[i], _ = roc_curve(y_test[:, i], y_score[:, i])
    roc_auc[i] = auc(fpr[i], tpr[i])

colors = cycle(["blue", "red", "green"])
plt.subplot(1,3,3)
for i, color in zip(range(n_classes), colors):
    plt.plot(fpr[i], tpr[i], color=color, lw=2,
             label=f"ROC clase {iris.target_names[i]} (AUC = {roc_auc[i]:.2f})")
plt.plot([0,1], [0,1], "k--")
plt.xlabel("False Positive Rate")
plt.ylabel("True Positive Rate")
plt.title("Curvas ROC (One-vs-Rest)")
plt.legend()

plt.tight_layout()
plt.show()
