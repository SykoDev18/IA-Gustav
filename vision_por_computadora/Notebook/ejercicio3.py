import cv2

# Cargar la imagen
img = cv2.imread("C:\\Users\\marco\\OneDrive\\Desktop\\Gustav\\image\\cacahuate.jpg")

# Generar miniatura de 100x100 píxeles
thumbnail = cv2.resize(img, (100, 100), interpolation=cv2.INTER_AREA)

# Guardar la miniatura como archivo .jpg
cv2.imwrite("thumbnail.jpg", thumbnail)

# Mostrar la miniatura
cv2.imshow("Miniatura 100x100", thumbnail)
cv2.waitKey(0)
cv2.destroyAllWindows()
