'''
	pip install spacy
	python -m spacy download en_core_web_sm

	 En el procesamiento de lenguaje natural (PLN), un chunk (del inglés fragmento o trozo) es una unidad o 
	 segmento de texto en que se divide un documento grande para facilitar su análisis o procesamiento.

'''

import spacy

# Cargar modelo de inglés
nlp = spacy.load("en_core_web_sm")

# Texto de ejemplo
texto = "The intelligent student from Hidalgo is learning Natural Language Processing."

# Procesar el texto
doc = nlp(texto)

# Mostrar tokens con etiquetas
print("Tokens y etiquetas gramaticales:")
for token in doc:
    print(f"{token.text:15} {token.pos_:10} {token.dep_:15} {token.head.text}")

# Mostrar los "chunks" (frases sintácticas)
print("\nFrases nominales (noun chunks):")
for chunk in doc.noun_chunks:
    print(f"- {chunk.text}")
