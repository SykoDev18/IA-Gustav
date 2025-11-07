'''
    Sigmoid: salida entre (0,1). Bueno para probabilidades, pero sufre de gradiente desvanecido.

    Tanh: salida entre (-1,1). Similar a sigmoide pero centrado en 0 → converge más rápido.

    ReLU: rápida y simple, evita saturación en positivo, muy usada en redes profundas.

    Leaky ReLU: variante que evita “neurona muerta” permitiendo gradiente pequeño en valores negativos.

    Softmax: convierte un vector en una distribución de probabilidades (suma=1). Ideal para clasificación multiclase.

'''

import numpy as np
import matplotlib.pyplot as plt

# ================================
# Funciones de activación y derivadas
# ================================

def sigmoid(x):
    return 1 / (1 + np.exp(-x))

def sigmoid_derivative(x):
    s = sigmoid(x)
    return s * (1 - s)

def tanh(x):
    return np.tanh(x)

def tanh_derivative(x):
    return 1 - np.tanh(x)**2

def relu(x):
    return np.maximum(0, x)

def relu_derivative(x):
    return np.where(x > 0, 1, 0)

def leaky_relu(x, alpha=0.01):
    return np.where(x > 0, x, alpha * x)

def leaky_relu_derivative(x, alpha=0.01):
    return np.where(x > 0, 1, alpha)

def softmax(x):
    exp_x = np.exp(x - np.max(x))  # estabilidad numérica
    return exp_x / np.sum(exp_x, axis=0)

# ================================
# Graficar funciones
# ================================
x = np.linspace(-5, 5, 200)

plt.figure(figsize=(12, 8))

plt.subplot(2, 3, 1)
plt.plot(x, sigmoid(x))
plt.title("Sigmoid")

plt.subplot(2, 3, 2)
plt.plot(x, tanh(x))
plt.title("Tanh")

plt.subplot(2, 3, 3)
plt.plot(x, relu(x))
plt.title("ReLU")

plt.subplot(2, 3, 4)
plt.plot(x, leaky_relu(x))
plt.title("Leaky ReLU")

plt.subplot(2, 3, 5)
# Softmax en vector de ejemplo
z = np.array([1, 2, 3])
plt.bar([1, 2, 3], softmax(z))
plt.title("Softmax (ejemplo)")

plt.tight_layout()
plt.show()
