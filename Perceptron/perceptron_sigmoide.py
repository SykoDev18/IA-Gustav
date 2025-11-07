import numpy as np

'''
    Perceptrón con activación sigmoide

    Curva ROC - AUC
'''

class PerceptronSigmoide:
    def __init__(self, input_size, lr=0.1, epochs=1000):
        self.weights = np.random.randn(input_size + 1) * 0.01  # incluye bias
        self.lr = lr
        self.epochs = epochs

    def sigmoid(self, x):
        return 1 / (1 + np.exp(-x))

    def sigmoid_derivative(self, x):
        return x * (1 - x)

    def predict(self, x):
        x = np.insert(x, 0, 1)  # añadir bias
        summation = np.dot(self.weights, x)
        return self.sigmoid(summation)

    def fit(self, X, y):
        for i in range(self.epochs):
            for xi, target in zip(X, y):
                xi = np.insert(xi, 0, 1)  # añadir bias
                summation = np.dot(self.weights, xi)
                output = self.sigmoid(summation)
                error = target - output
                # Gradiente descendente
                self.weights += self.lr * error * self.sigmoid_derivative(output) * xi
        print(f"Epoca No. {i}")

# -----------------------------
# Ejemplo: función lógica OR
# -----------------------------
X = np.array([
    [0, 0],
    [0, 1],
    [1, 0],
    [1, 1]
])
#y = np.array([0, 1, 1, 1])  # salida esperada OR
y = np.array([0, 0, 0, 1])  # salida esperada AND
#y = np.array([]) salida espera NOT
#y = np.array([]) salida espera XOR

# Crear y entrenar perceptrón
p = PerceptronSigmoide(input_size=2, lr=0.2, epochs=1000)
p.fit(X, y)

# Probar perceptrón entrenado
for xi in X:
    salida = p.predict(xi)
    print(f"Entrada: {xi}, Salida (prob): {salida:.4f}, Clasificación: {int(salida >= 0.5)}")
