import spacy

# Load Spanish small model for lemmatization
nlp = spacy.load("es_core_news_sm")

# Sample Spanish sentences with different word forms
texto = (
    "Los niños estaban jugando en el parque. "
    "Luego, el niño corre hacia sus padres y les cuenta cómo corrió rápidamente."
)

# Process the text with SpaCy
Doc = nlp(texto)

# Prepare a list to store lemmatization results
results = []

# Iterate through each token and collect its lemma and POS
for token in Doc:
    results.append((token.text, token.lemma_, token.pos_))

# Print original text and the lemmatization results
print("Texto original:")
print(texto)
print("\nLematización (palabra -> lema / POS):")
for palabra, lema, pos in results:
    print(f"{palabra} -> {lema} ({pos})")
