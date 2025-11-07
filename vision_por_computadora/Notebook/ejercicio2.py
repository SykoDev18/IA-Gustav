import cv2

img = cv2.imread("C:\\Users\\marco\\OneDrive\\Desktop\\Gustav\\image\\Lena-original-gray.png")

# Redimensionar al 300% con diferentes métodos de interpolación
img_nearest = cv2.resize(img, None, fx=3, fy=3, interpolation=cv2.INTER_NEAREST)
img_linear = cv2.resize(img, None, fx=3, fy=3, interpolation=cv2.INTER_LINEAR)
img_cubic = cv2.resize(img, None, fx=3, fy=3, interpolation=cv2.INTER_CUBIC)

# Mostrar las imágenes
cv2.imshow("Original", img)
cv2.imshow("INTER_NEAREST (Vecino más cercano)", img_nearest)
cv2.imshow("INTER_LINEAR (Bilineal)", img_linear)
cv2.imshow("INTER_CUBIC (Bicúbico)", img_cubic)

cv2.waitKey(0)
cv2.destroyAllWindows()
