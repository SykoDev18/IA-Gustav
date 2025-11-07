import cv2

img = cv2.imread("C:\\Users\\marco\\OneDrive\\Desktop\\Gustav\\image\\Lena-original-gray.png")

            # Reducir al 50%
img_small = cv2.resize(img, None, fx=0.5, fy=0.5, interpolation=cv2.INTER_AREA)

            # Aumentar al 200%
img_large = cv2.resize(img, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC)

cv2.imshow("Original", img)
cv2.imshow("Reducida", img_small)
cv2.imshow("Ampliada", img_large)
cv2.waitKey(0)
cv2.destroyAllWindows()