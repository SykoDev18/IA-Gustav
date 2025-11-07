# Instalar NLTK (solo la primera vez)
# pip install nltk

import nltk
from nltk.tokenize import word_tokenize

# Descargar recursos necesarios
nltk.download('punkt')

# Texto de ejemplo
texto = "Los estudiantes aprenden programación con entusiasmo."

# Tokenización
tokens = word_tokenize(texto)

print("Tokens:", tokens)
