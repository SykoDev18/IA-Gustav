import cv2

# Cargar la imagen
img = cv2.imread("C:\\Users\\marco\\OneDrive\\Desktop\\Gustav\\image\\cacahuate.jpg")

# Redimensionamiento progresivo
# Primero al 75%
img_75 = cv2.resize(img, None, fx=0.75, fy=0.75, interpolation=cv2.INTER_AREA)

# Luego al 50% (desde la original)
img_50 = cv2.resize(img, None, fx=0.5, fy=0.5, interpolation=cv2.INTER_AREA)

# Luego al 25% (desde la original)
img_25 = cv2.resize(img, None, fx=0.25, fy=0.25, interpolation=cv2.INTER_AREA)

# Mostrar las imágenes
cv2.imshow("Original", img)
cv2.imshow("75%", img_75)
cv2.imshow("50%", img_50)
cv2.imshow("25%", img_25)

cv2.waitKey(0)
cv2.destroyAllWindows()