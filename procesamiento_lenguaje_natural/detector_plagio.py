'''
	pip install scikit-learn spacy pandas numpy
	python -m spacy download es_core_news_md

	1.- Limpia los textos (lematización, stopwords, minúsculas).

	2.- Calcula la representación TF-IDF, que mide la importancia de cada palabra en relación con los textos.

	3.- Calcula la similitud del coseno entre los vectores resultantes.

	4.- Muestra los pares con similitud superior a un umbral (por defecto, > 0.6) → posibles plagios o redacciones muy parecidas.


	La lematización es el proceso de reducir una palabra a su forma base o “lema”, que representa su significado canónico.
	A diferencia de la simple eliminación de terminaciones (como en la stemming), la lematización considera la morfología y el contexto gramatical de la palabra.

	Ejemplo:
	Palabra original	Lema (forma base)	Tipo de palabra
	estudiando				estudiar			verbo
	estudios				estudio				sustantivo
	mejores					bueno				adjetivo
	fui						ir					verbo

	En todos los casos, la palabra cambia de forma según tiempo verbal, número o género,
	pero su lema conserva el significado original.
'''

import spacy
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Cargar modelo de spaCy para español
nlp = spacy.load("es_core_news_md")

# ============================
# 1 Dataset de ejemplo
# ============================

textos = {
    "Texto_1": "La inteligencia artificial es una rama de la informática que estudia cómo lograr que las máquinas imiten la inteligencia humana.",
    "Texto_2": "La inteligencia artificial se encarga de que las computadoras realicen tareas que requieren inteligencia humana.",
    "Texto_3": "El fútbol es un deporte muy popular que se juega en casi todo el mundo.",
    "Texto_4": "La inteligencia artificial es una disciplina que busca crear máquinas inteligentes similares a los humanos."
}

df = pd.DataFrame(list(textos.items()), columns=["ID", "Texto"])

# ============================
# 2 Limpieza básica con spaCy
# ============================

def limpiar_texto(texto):
    doc = nlp(texto.lower())
    tokens = [t.lemma_ for t in doc if not t.is_stop and t.is_alpha]
    return " ".join(tokens)

df["Limpio"] = df["Texto"].apply(limpiar_texto)

# ============================
# 3 Vectorización con TF-IDF
# ============================

vectorizador = TfidfVectorizer()
matriz_tfidf = vectorizador.fit_transform(df["Limpio"])

# ============================
# 4 Cálculo de similitud (coseno)
# ============================

similitud = cosine_similarity(matriz_tfidf)

# Mostrar matriz de similitud
print("\n Matriz de similitud (TF-IDF):\n")
sim_df = pd.DataFrame(similitud, index=df["ID"], columns=df["ID"])
print(sim_df.round(2))

# ============================
# 5 Reporte de posibles plagios
# ============================

print("\n Posibles coincidencias altas (similitud > 0.6):\n")
for i in range(len(df)):
    for j in range(i+1, len(df)):
        if similitud[i][j] > 0.6:
            print(f"{df['ID'][i]} ↔ {df['ID'][j]} → Similitud: {similitud[i][j]:.2f}")
