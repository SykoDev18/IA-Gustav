import spacy

# Cargar el modelo de SpaCy para inglés
nlp = spacy.load('en_core_web_sm')

# Texto de ejemplo en inglés que contiene varias entidades nombradas
texto = (
    "Apple today announced the second generation iPhone SE, a powerful new "
    "iPhone featuring a 4.7-inch Retina HD display."
)

# Procesar el texto
doc = nlp(texto)

# Imprimir tokens
print("Tokens:")
for token in doc:
    print(f"{token.text} - {token.pos_} - {token.dep_}")

# Imprimir entidades nombradas
print("\nNamed Entities:")
for ent in doc.ents:
    print(f"{ent.text} - {ent.label_} - {spacy.explain(ent.label_)}")

# Imprimir oraciones
print("\nSentences:")
for sent in doc.sents:
    print(sent.text)