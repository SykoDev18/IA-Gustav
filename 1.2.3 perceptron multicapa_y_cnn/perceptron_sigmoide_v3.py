import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.metrics import roc_curve, auc
from sklearn.datasets import make_classification

'''
    Perceptrón con activación sigmoide
    Dataset ficticio con 5 atributos
    Curvas: pérdida, precisión y ROC
    Guardado/carga del modelo y prueba con nuevo ejemplo

    P E R C E P T R O N

    Entrenamiento:
    
    La Curva de Pérdida (Loss Curve) en una Red Neuronal Artificial (ANN) 
    es una de las herramientas principales para interpretar si el entrenamiento está siendo adecuado. 

    ¿Qué representa la Curva de Pérdida?

        El eje x suele ser el número de épocas (epochs).

        El eje y es el valor de la función de pérdida (loss).

        Normalmente se muestran dos curvas:

        Training Loss → error en los datos de entrenamiento.

        Validation Loss → error en los datos de validación (no vistos por el modelo durante el entrenamiento).
    
    Ejemplo visual de interpretación:
        Caso ideal:
        Training Loss ↓↓↓ Validation Loss ↓↓ → convergen y se estabilizan.

        Overfitting:
        Training Loss ↓↓↓ Validation Loss ↑ → el modelo memoriza.

        Underfitting:
        Training Loss alta Validation Loss alta → el modelo no aprendió.


'''

class PerceptronSigmoide:
    def __init__(self, input_size, lr=0.1, epochs=1000):
        self.weights = np.random.randn(input_size + 1) * 0.01  # incluye bias
        self.lr = lr
        self.epochs = epochs
        self.history = {"loss": [], "val_loss": [], "accuracy": [], "val_accuracy": []}
        self.X_val = None
        self.y_val = None

    def sigmoid(self, x):
        return 1 / (1 + np.exp(-x))

    def sigmoid_derivative(self, x):
        return x * (1 - x)

    def predict(self, x):
        x = np.insert(x, 0, 1)  # añadir bias
        summation = np.dot(self.weights, x)
        return self.sigmoid(summation)

    def compute_loss(self, y_true, y_pred):
        return np.mean((y_true - y_pred) ** 2)

    def compute_accuracy(self, y_true, y_pred):
        y_pred_class = (y_pred >= 0.5).astype(int)
        return np.mean(y_true == y_pred_class)

    def fit(self, X_train, y_train, X_val=None, y_val=None):
        self.X_val, self.y_val = X_val, y_val
        for epoch in range(self.epochs):
            for xi, target in zip(X_train, y_train):                
                xi = np.insert(xi, 0, 1)  # añadir bias
                summation = np.dot(self.weights, xi)
                output = self.sigmoid(summation)
                error = target - output
                # Gradiente descendente
                self.weights += self.lr * error * self.sigmoid_derivative(output) * xi

            # ---- Registrar métricas por época ----
            y_train_pred = np.array([self.predict(xi) for xi in X_train])
            loss = self.compute_loss(y_train, y_train_pred)
            acc = self.compute_accuracy(y_train, y_train_pred)

            self.history["loss"].append(loss)
            self.history["accuracy"].append(acc)

            if X_val is not None and y_val is not None:
                y_val_pred = np.array([self.predict(xi) for xi in X_val])
                val_loss = self.compute_loss(y_val, y_val_pred)
                val_acc = self.compute_accuracy(y_val, y_val_pred)

                self.history["val_loss"].append(val_loss)
                self.history["val_accuracy"].append(val_acc)

        print(f"✅ Entrenamiento completado")
        print(f"Accuracy final (Train): {self.history['accuracy'][-1]:.4f}")
        if self.history["val_accuracy"]:
            print(f"Accuracy final (Val): {self.history['val_accuracy'][-1]:.4f}")

    def save(self, filename="perceptron_sigmoide.npz"):
        np.savez(filename, weights=self.weights)
        print(f"💾 Modelo guardado en {filename}")

    def load(self, filename="perceptron_sigmoide.npz"):
        data = np.load(filename)
        self.weights = data["weights"]
        print(f"📂 Modelo cargado desde {filename}")

    def plot_all(self):
        plt.figure(figsize=(18,5))

        # Pérdida
        plt.subplot(1,3,1)
        plt.plot(self.history["loss"], label="Entrenamiento")
        if self.history["val_loss"]:
            plt.plot(self.history["val_loss"], label="Validación")
        plt.title("Curva de Pérdida")
        plt.xlabel("Época")
        plt.ylabel("Loss")
        plt.legend()

        # Precisión
        plt.subplot(1,3,2)
        plt.plot(self.history["accuracy"], label="Entrenamiento")
        if self.history["val_accuracy"]:
            plt.plot(self.history["val_accuracy"], label="Validación")
        plt.title("Curva de Precisión")
        plt.xlabel("Época")
        plt.ylabel("Accuracy")
        plt.legend()

        # Curva ROC
        if self.X_val is not None and self.y_val is not None:
            y_score = np.array([self.predict(xi) for xi in self.X_val])
            fpr, tpr, _ = roc_curve(self.y_val, y_score)
            roc_auc = auc(fpr, tpr)

            plt.subplot(1,3,3)
            plt.plot(fpr, tpr, color="blue", lw=2, label=f"ROC curve (AUC = {roc_auc:.2f})")
            plt.plot([0,1], [0,1], "k--", lw=1)
            plt.xlabel("False Positive Rate")
            plt.ylabel("True Positive Rate")
            plt.title("Curva ROC")
            plt.legend(loc="lower right")

        plt.tight_layout()
        plt.show()


# -----------------------------
# Dataset ficticio con 5 atributos y clase binaria
# -----------------------------
X, y = make_classification(n_samples=200, n_features=5, n_informative=3, n_redundant=0, random_state=42)

# Separar en entrenamiento y validación
X_train, X_val, y_train, y_val = train_test_split(X, y, test_size=0.3, random_state=42)

# Crear y entrenar perceptrón
p = PerceptronSigmoide(input_size=5, lr=0.1, epochs=300)
p.fit(X_train, y_train, X_val, y_val)

# Guardar modelo
p.save()

# Cargar modelo en un nuevo objeto
p2 = PerceptronSigmoide(input_size=5)
p2.load()

# Clasificar un nuevo ejemplo ficticio
nuevo = np.array([0.5, -1.2, 0.3, 0.8, -0.5])  # vector de 5 atributos
salida = p2.predict(nuevo)
print(f"\n🔮 Nuevo ejemplo {nuevo}, Salida (prob): {salida:.4f}, Clasificación: {int(salida >= 0.5)}")

# Graficar métricas
p.plot_all()
