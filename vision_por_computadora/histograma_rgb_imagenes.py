import cv2
from matplotlib import pyplot as plt

# 1. Cargar imagen en color
img = cv2.imread("C:\\Users\\marco\\OneDrive\\Desktop\\Gustav\\image\\hola.jpg")

# 2. Separar canales
colors = ("b", "g", "r")  # OpenCV usa BGR
plt.figure(figsize=(8,4))
plt.title("Histograma de colores")
plt.xlabel("Intensidad")
plt.ylabel("Número de píxeles")

for i, col in enumerate(colors):
    hist = cv2.calcHist([img], [i], None, [256], [0,256])
    plt.plot(hist, color=col)
    plt.xlim([0,256])

plt.show()
