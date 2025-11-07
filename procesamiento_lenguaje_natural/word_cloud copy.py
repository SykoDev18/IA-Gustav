# pip install wordcloud matplotlib pillow numpy

from wordcloud import WordCloud, STOPWORDS
import matplotlib.pyplot as plt
from PIL import Image
import numpy as np

# Texto de ejemplo
texto = """
En procesamiento de lenguaje natural (Natural Language Processing), el término “chunks” se refiere a fragmentos o grupos de palabras que forman unidades significativas dentro de una oración.

Este proceso se llama chunking o shallow parsing (análisis sintáctico superficial).
"""

# Stopwords personalizadas
stopwords = set(STOPWORDS)
stopwords.update(["es", "un", "de", "y", "para", "se", "muy", "más"])

# Cargar imagen para la forma (ejemplo: un corazón)
# Asegúrate de tener un archivo 'heart.png' en la misma carpeta
mask = np.array(Image.open("C:\\Users\\marco\\OneDrive\\Desktop\\Gustav\\procesamiento_lenguaje_natural\\heart.png"))

# Crear la nube de palabras con forma y colores
nube = WordCloud(
    width=800,
    height=800,
    background_color='white',
    stopwords=stopwords,
    mask=mask,
    contour_width=3,
    contour_color='red',
    colormap='rainbow'  # Puedes cambiar a 'plasma', 'viridis', 'cool', etc.
).generate(texto)

# Mostrar la nube
plt.figure(figsize=(8,8))
plt.imshow(nube, interpolation='bilinear')
plt.axis('off')
plt.show()
