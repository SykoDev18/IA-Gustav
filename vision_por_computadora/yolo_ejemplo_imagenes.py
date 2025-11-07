
'''
    pip install ultralytics

'''

from ultralytics import YOLO
import cv2

# --- 1. Cargar modelo preentrenado YOLO ---
# Puedes usar 'yolov8n.pt' (nano, rápido), 'yolov8s.pt' (small, más preciso), etc.
model = YOLO("yolov8n.pt")

# --- 2. Cargar imagen ---
img_path = "C:\\Users\\marco\\OneDrive\\Desktop\\Gustav\\image\\dog.png"   # cambia por tu imagen
results = model(img_path)  # detección

# --- 3. Mostrar resultados ---
for r in results:
    
    img = r.plot()

    # Mostrar con OpenCV
    cv2.imshow("Detecciones YOLO", img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
