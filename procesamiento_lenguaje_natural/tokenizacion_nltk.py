import nltk
from nltk.tokenize import word_tokenize, sent_tokenize

# Ensure necessary NLTK data packages are available
nltk.download('punkt', quiet=True)
nltk.download('punkt_tab', quiet=True)

texto = (
    "Hola! Estoy aprendiendo procesamiento de lenguaje natural. "
    "¿Puedes ayudarme a tokenizar este texto usando NLTK?"
)

palabras = word_tokenize(texto, language='spanish')

oraciones = sent_tokenize(texto, language='spanish')

print('Tokens de palabras:')
print(palabras)

print('\nTokens de oraciones:')
print(oraciones)
