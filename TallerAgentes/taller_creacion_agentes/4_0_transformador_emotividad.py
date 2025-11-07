'''
	pip install transformers

'''

from transformers import pipeline

# Cargamos el modelo multilingüe (funciona en español)
sentiment_pipeline = pipeline(
    "sentiment-analysis",
    model="nlptown/bert-base-multilingual-uncased-sentiment"
)

# Ejemplos en español
sentences = [
    "Me gusta la Inteligencia Artificial.",
    "No me gusta la coca-cola.",
    "El futbol ayuda a nivelar nuestros niveles de estrés."
]

# Analizar sentimientos
results = sentiment_pipeline(sentences)

# Mostrar resultados
for sentence, result in zip(sentences, results):
    print(f"Texto: {sentence}")
    print(f"Etiqueta: {result['label']}, Puntaje: {result['score']:.4f}\n")
