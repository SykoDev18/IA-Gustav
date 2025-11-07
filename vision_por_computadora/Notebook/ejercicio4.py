import cv2

# Cargar la imagen
img = cv2.imread("C:\\Users\\marco\\OneDrive\\Desktop\\Gustav\\image\\cacahuate.jpg")

# Redimensionar a tamaño fijo de 224x224 píxeles
img_resized = cv2.resize(img, (224, 224), interpolation=cv2.INTER_AREA)

# Mostrar la imagen original y la redimensionada
cv2.imshow("Original", img)
cv2.imshow("Redimensionada 224x224", img_resized)

cv2.waitKey(0)
cv2.destroyAllWindows()