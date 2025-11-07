'''
	pip install textblob
	python -m textblob.download_corpora
'''

from textblob import TextBlob

texto = "Python es un lenguaje de programación increíble y fácil de aprender."
blob = TextBlob(texto)

# Obtener sentimiento
sentiment = blob.sentiment  # Esto devuelve un objeto con polarity y subjectivity

# Imprimir la polaridad (positivo/negativo) y subjetividad
print('Polaridad:', sentiment.polarity)      # -1 a 1
print('Subjetividad:', sentiment.subjectivity)  # 0 a 1

# Por ejemplo, determinar si es positivo o negativo
if sentiment.polarity > 0:
    print("El texto es positivo")
elif sentiment.polarity < 0:
    print("El texto es negativo")
else:
    print("El texto es neutral")

