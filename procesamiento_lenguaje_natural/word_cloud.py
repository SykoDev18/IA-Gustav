# pip install wordcloud matplotlib pillow numpy

from wordcloud import WordCloud, STOPWORDS
import matplotlib.pyplot as plt
from PIL import Image
import numpy as np
from collections import Counter
import re

# Texto de ejemplo
texto = """
¡Buena pregunta! A* es uno de los algoritmos de búsqueda heurística más usados porque combina optimalidad con eficiencia cuando se diseña bien la heurística. Abajo te explico qué problemas reales resuelve, aplicaciones en ciencia y consideraciones prácticas.
"""

# Stopwords personalizadas
stopwords = set(STOPWORDS)
stopwords.update(["es", "un", "de", "y", "para", "se", "muy", "más"])

def analizar_frecuencia_palabras(texto, stopwords, top_n=10):
    """
    Analiza la frecuencia de palabras en el texto y muestra las más y menos repetidas.
    
    Args:
        texto (str): El texto a analizar
        stopwords (set): Conjunto de palabras a excluir
        top_n (int): Número de palabras a mostrar (por defecto 10)
    """
    # Limpiar y tokenizar el texto
    palabras = re.findall(r'\b\w+\b', texto.lower())
    
    # Filtrar stopwords y palabras cortas
    palabras_filtradas = [
        palabra for palabra in palabras 
        if palabra not in stopwords and len(palabra) > 2
    ]
    
    # Contar frecuencias
    contador = Counter(palabras_filtradas)
    
    # Obtener las más comunes y menos comunes
    mas_comunes = contador.most_common(top_n)
    menos_comunes = contador.most_common()[-top_n:][::-1]  # Invertir para mostrar de menor a mayor
    
    # Mostrar resultados
    print("=" * 60)
    print(f"📊 ANÁLISIS DE FRECUENCIA DE PALABRAS")
    print("=" * 60)
    print(f"\nTotal de palabras únicas: {len(contador)}")
    print(f"Total de palabras procesadas: {len(palabras_filtradas)}")
    
    print(f"\n🔥 TOP {len(mas_comunes)} PALABRAS MÁS REPETIDAS:")
    print("-" * 60)
    for i, (palabra, frecuencia) in enumerate(mas_comunes, 1):
        barra = "█" * int(frecuencia * 2)
        print(f"{i:2d}. {palabra:20s} | {frecuencia:3d} veces {barra}")
    
    print(f"\n❄️  TOP {len(menos_comunes)} PALABRAS MENOS REPETIDAS:")
    print("-" * 60)
    for i, (palabra, frecuencia) in enumerate(menos_comunes, 1):
        barra = "░" * frecuencia
        print(f"{i:2d}. {palabra:20s} | {frecuencia:3d} veces {barra}")
    
    print("=" * 60)
    
    return contador

def clasificar_importancia_palabras(contador, texto):
    """
    Clasifica las palabras por importancia según su frecuencia de aparición.
    
    Args:
        contador (Counter): Contador de frecuencias de palabras
        texto (str): Texto original para calcular porcentajes
    """
    total_palabras = sum(contador.values())
    
    # Definir categorías de importancia basadas en frecuencia
    muy_importantes = []
    importantes = []
    moderadas = []
    poco_importantes = []
    
    for palabra, frecuencia in contador.items():
        porcentaje = (frecuencia / total_palabras) * 100
        
        if frecuencia >= 5:  # Aparece 5+ veces
            muy_importantes.append((palabra, frecuencia, porcentaje))
        elif frecuencia >= 3:  # Aparece 3-4 veces
            importantes.append((palabra, frecuencia, porcentaje))
        elif frecuencia == 2:  # Aparece 2 veces
            moderadas.append((palabra, frecuencia, porcentaje))
        else:  # Aparece 1 vez
            poco_importantes.append((palabra, frecuencia, porcentaje))
    
    # Ordenar cada categoría por frecuencia
    muy_importantes.sort(key=lambda x: x[1], reverse=True)
    importantes.sort(key=lambda x: x[1], reverse=True)
    moderadas.sort(key=lambda x: x[1], reverse=True)
    poco_importantes.sort(key=lambda x: x[1], reverse=True)
    
    # Mostrar resultados
    print("\n" + "=" * 60)
    print(f"🎯 CLASIFICACIÓN DE IMPORTANCIA DE PALABRAS")
    print("=" * 60)
    print(f"Total de palabras analizadas: {total_palabras}\n")
    
    if muy_importantes:
        print(f"⭐⭐⭐ MUY IMPORTANTES (5+ apariciones): {len(muy_importantes)} palabras")
        print("-" * 60)
        for palabra, frec, porc in muy_importantes[:10]:  # Mostrar máximo 10
            print(f"  • {palabra:20s} → {frec:2d} veces ({porc:5.2f}%) 🔥🔥🔥")
    
    if importantes:
        print(f"\n⭐⭐ IMPORTANTES (3-4 apariciones): {len(importantes)} palabras")
        print("-" * 60)
        for palabra, frec, porc in importantes[:10]:
            print(f"  • {palabra:20s} → {frec:2d} veces ({porc:5.2f}%) 🔥🔥")
    
    if moderadas:
        print(f"\n⭐ MODERADAS (2 apariciones): {len(moderadas)} palabras")
        print("-" * 60)
        for palabra, frec, porc in moderadas[:10]:
            print(f"  • {palabra:20s} → {frec:2d} veces ({porc:5.2f}%) 🔥")
    
    if poco_importantes:
        print(f"\n◾ POCO IMPORTANTES (1 aparición): {len(poco_importantes)} palabras")
        print("-" * 60)
        if len(poco_importantes) <= 10:
            for palabra, frec, porc in poco_importantes:
                print(f"  • {palabra:20s} → {frec:2d} vez   ({porc:5.2f}%)")
        else:
            print(f"  (Mostrando solo algunas de {len(poco_importantes)} palabras)")
            for palabra, frec, porc in poco_importantes[:10]:
                print(f"  • {palabra:20s} → {frec:2d} vez   ({porc:5.2f}%)")
    
    # Resumen estadístico
    print("\n" + "=" * 60)
    print("📈 RESUMEN DE IMPORTANCIA:")
    print("-" * 60)
    print(f"  ⭐⭐⭐ Muy importantes:    {len(muy_importantes):3d} palabras")
    print(f"  ⭐⭐   Importantes:        {len(importantes):3d} palabras")
    print(f"  ⭐     Moderadas:          {len(moderadas):3d} palabras")
    print(f"  ◾     Poco importantes:   {len(poco_importantes):3d} palabras")
    print("=" * 60)


# Analizar frecuencia de palabras ANTES de crear la nube
frecuencias = analizar_frecuencia_palabras(texto, stopwords, top_n=10)

# Clasificar palabras por importancia
clasificar_importancia_palabras(frecuencias, texto)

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
