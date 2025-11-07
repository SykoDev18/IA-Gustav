from ultralytics import YOLO
import cv2

# Cargar modelo
model = YOLO("yolov8n.pt")

# Abrir cámara (0 = cámara principal)
cap = cv2.VideoCapture(0)
if not cap.isOpened():
    raise RuntimeError("No se pudo abrir la cámara.")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Inferencia en cada frame
    results = model(frame, conf=0.25, imgsz=640)
    annotated_frame = results[0].plot()  # dibuja las cajas detectadas

    # Mostrar resultado
    cv2.imshow("YOLOv8 - Webcam", annotated_frame)

    # Salir con la tecla 'q'
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
