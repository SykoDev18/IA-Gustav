import cv2
import numpy as np

# --- Iniciar captura de video ---
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("No se pudo acceder a la cámara.")
    exit()

# --- Bucle para procesar cada fotograma ---
while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Convertir a escala de grises para filtros
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # --- Aplicar filtros ---
    # Filtro de promedio (5x5)
    avg_blur = cv2.blur(gray, (5, 5))

    # Filtro Gaussiano (5x5, sigma=0)
    gauss_blur = cv2.GaussianBlur(gray, (5, 5), 0)

    # Filtro de mediana (5)
    median_blur = cv2.medianBlur(gray, 5)

    # --- Mostrar resultados en ventanas separadas ---
    cv2.imshow('Original', gray)
    cv2.imshow('Filtro Promedio', avg_blur)
    cv2.imshow('Filtro Gaussiano', gauss_blur)
    cv2.imshow('Filtro Mediana', median_blur)

    # --- Salir con 'q' ---
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# --- Liberar recursos ---
cap.release()
cv2.destroyAllWindows()