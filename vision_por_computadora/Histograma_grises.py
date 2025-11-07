import cv2
from matplotlib import pyplot as plt

# 1. Cargar imagen
img = cv2.imread("C:\\Users\\marco\\OneDrive\\Desktop\\Gustav\\image\\entre-ciel-et-terre.jpg")

# 2. Convertir a escala de grises
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# 3. Calcular histograma
hist = cv2.calcHist([gray], [0], None, [256], [0,256])

# 4. Plot
plt.figure(figsize=(8,4))
plt.title("Histograma en escala de grises")
plt.xlabel("Intensidad (Nivel de brillo)")
plt.ylabel("Número de píxeles")
plt.plot(hist, color='black')
plt.xlim([0,256])

plt.show()
