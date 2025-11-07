from transformers import pipeline

# Cargamos un pipeline de clasificación de imágenes
# "google/vit-base-patch16-224" es un Vision Transformer preentrenado en ImageNet
image_classifier = pipeline(
    task="image-classification",
    model="google/vit-base-patch16-224"
)


# Clasificar la imagen
results = image_classifier("camello.png")

# Mostrar resultados
for result in results:
    print(f"Etiqueta: {result['label']}, Puntaje: {result['score']:.4f}")
