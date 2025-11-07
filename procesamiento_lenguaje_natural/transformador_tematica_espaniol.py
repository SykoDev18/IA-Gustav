from transformers import pipeline

# Cargamos un clasificador multilingüe para zero-shot
classifier = pipeline("zero-shot-classification",
                      model="joeddav/xlm-roberta-large-xnli")

# Texto en español
texto = "La inflación en México ha impactado los precios de la canasta básica."

# Posibles temáticas (pueden ser en español también)
tematicas = ["economía", "política", "deportes", "tecnología", "salud"]

# Clasificación
resultado = classifier(texto, candidate_labels=tematicas)

print(resultado)
    