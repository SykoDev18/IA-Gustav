import spacy

# Cargar el modelo de SpaCy para español
nlp = spacy.load('es_core_news_sm')

# Texto de ejemplo en español
texto = "Hola soy ian me gusta el fortnite y tambien una chica llamada karen(ya se dio cuenta de lo obvio que pena >_<) y programa en piton y vivo en apasco."

# Procesar el texto
doc = nlp(texto)

# Imprimir tokens
print("Tokens:")
for token in doc:
    print(f"{token.text} - {token.pos_} - {token.dep_}")

# Imprimir entidades nombradas
print("\nEntidades nombradas:")
for ent in doc.ents:
    print(f"{ent.text} - {ent.label_}")

# Imprimir oraciones
print("\nOraciones:")
for sent in doc.sents:
    print(sent.text)