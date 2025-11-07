'''
	pip install spacy scikit-learn pandas matplotlib
	python -m spacy download es_core_news_md


    ARROJA ESTA SALIDA:

        * negativo

            precision = 0.00: No se predijo correctamente ningún texto como “negativo”.

            recall = 0.00: No había ejemplos de “negativo” en el conjunto de prueba (support = 0.0), o el modelo no los reconoció.

            f1-score = 0.00: Como no hubo aciertos, la métrica combinada también es cero.

            support = 0.0: No existía ninguna muestra con esa etiqueta en el conjunto de prueba (o se redondeó a 0.0 si solo había una muestra total).

        * positivo

            precision = 0.00: El modelo no clasificó correctamente el único ejemplo positivo.

            recall = 0.00: No logró identificar el ejemplo real positivo.

            f1-score = 0.00: Sin aciertos, el F1 también es cero.

            support = 1.0: Solo había una muestra en el conjunto de prueba (lo cual es demasiado pequeño para evaluar rendimiento).

        * Totales

            accuracy = 0.00: El modelo no acertó ninguna predicción (0 correctas de 1 posible).

            macro avg: Media simple entre las clases → 0.00 en todo.

            weighted avg: Media ponderada según el número de muestras por clase → también 0.00.

        
        * 3. Qué te indica este resultado

            Este reporte muestra que:

            Tu conjunto de prueba es demasiado pequeño (solo 1 muestra).

            No hay suficientes ejemplos para calcular métricas significativas.

            Por eso, todo aparece como 0.00, incluso si el modelo funcionara bien en general.

'''

import spacy
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.svm import LinearSVC
from sklearn.metrics import classification_report

nlp = spacy.load("es_core_news_md")

# Ejemplo de dataset
data = pd.DataFrame({
    "texto": [
        "Me encanta este producto, es increíble.",
        "Odio cuando no funciona correctamente.",
        "Está bien, pero podría ser mejor."
    ],
    "sentimiento": ["positivo", "negativo", "neutral"]
})

# Preprocesamiento
def preprocess(text):
    doc = nlp(text.lower())
    tokens = [t.lemma_ for t in doc if not t.is_stop and t.is_alpha]
    return " ".join(tokens)

data["texto_proc"] = data["texto"].apply(preprocess)

#3. Vectorización y entrenamiento
X = [nlp(text).vector for text in data["texto_proc"]]
y = data["sentimiento"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

clf = LinearSVC()
clf.fit(X_train, y_train)

y_pred = clf.predict(X_test)

print(classification_report(y_test, y_pred))


#Prueba con texto nuevo
def analizar_sentimiento(texto):
    vec = nlp(preprocess(texto)).vector.reshape(1, -1)
    return clf.predict(vec)[0]

print(analizar_sentimiento("Me encanta"))
