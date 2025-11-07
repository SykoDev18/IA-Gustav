
'''
    pip install opencv-python

    Espacio de color RGB
'''

import cv2

# --- Cargar imagen ---
imagen = cv2.imread('C:\\Users\\marco\\OneDrive\\Desktop\\Gustav\\image\\dog.png')

if imagen is None:
    raise FileNotFoundError("No se pudo cargar la imagen. Verifica el nombre o la ruta.")

# --- Convertir a escala de grises ---
img_gris = cv2.cvtColor(imagen, cv2.COLOR_BGR2GRAY)
cv2.imshow('Gris', img_gris)

# --- Convertir de gris a RGB (3 canales) ---
img_convertida = cv2.cvtColor(img_gris, cv2.COLOR_GRAY2BGR)
cv2.imshow('Gris convertida (3 canales)', img_convertida)

# --- Canal azul ---
b = img_convertida.copy()
b[:, :, 1] = 0   # quitar verde
b[:, :, 2] = 0   # quitar rojo
cv2.imshow('Canal Azul (B)', b)

# --- Canal verde ---
g = img_convertida.copy()
g[:, :, 0] = 0   # quitar azul
g[:, :, 2] = 0   # quitar rojo
cv2.imshow('Canal Verde (G)', g)

# --- Canal rojo ---
r = img_convertida.copy()
r[:, :, 0] = 0   # quitar azul
r[:, :, 1] = 0   # quitar verde
cv2.imshow('Canal Rojo (R)', r)

# --- arcoiris ---
arcoiris = cv2.merge((
    b[:, :, 0], 
    g[:, :, 1], 
    r[:, :, 2]))
cv2.imshow('Arcoiris (BGR)', arcoiris)


# --- Esperar y cerrar ventanas ---
cv2.waitKey(0)  #presiona la tecla '0', para cerrar todas las ventanas!
cv2.destroyAllWindows()
