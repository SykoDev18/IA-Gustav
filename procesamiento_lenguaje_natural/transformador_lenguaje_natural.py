from transformers import pipeline
import numpy as np

# Inicializar el clasificador
classifier = pipeline("zero-shot-classification", model="facebook/bart-large-mnli")

# Definir categorías temáticas
labels = [
    "tecnología",
    "ciencia",
    "deportes",
    "política",
    "salud",
    "educación",
    "arte",
    "economía"
]

# Lista de textos de ejemplo
textos = [
    "El nuevo avance en inteligencia artificial está revolucionando la medicina.",
    "El equipo ganó el campeonato nacional tras un partido muy intenso.",
    "El congreso aprobó una nueva reforma económica.",
]

# Clasificación
for texto in textos:
    result = classifier(texto, candidate_labels=labels)

    # Mejor etiqueta y confianza
    mejor_etiqueta = result["labels"][0]
    confianza = result["scores"][0] 

    print("Texto:", texto)
    print("   Etiqueta predicha:", mejor_etiqueta)
    print("   Confianza:", round(confianza, 4))
    print("-" * 80)
