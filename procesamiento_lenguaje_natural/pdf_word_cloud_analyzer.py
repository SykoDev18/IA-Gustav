# pip install PyPDF2 wordcloud matplotlib pillow numpy

import PyPDF2
from wordcloud import WordCloud, STOPWORDS
import matplotlib.pyplot as plt
from PIL import Image
import numpy as np
from collections import Counter
import re
import os

def extraer_texto_pdf(ruta_pdf, pagina_inicio=None, pagina_fin=None):
    """
    Extrae texto de un archivo PDF.
    
    Args:
        ruta_pdf (str): Ruta al archivo PDF
        pagina_inicio (int): Página de inicio (None = todas desde el inicio)
        pagina_fin (int): Página final (None = todas hasta el final)
    
    Returns:
        str: Texto extraído del PDF
    """
    texto_completo = ""
    
    try:
        with open(ruta_pdf, "rb") as file:
            reader = PyPDF2.PdfReader(file)
            total_paginas = len(reader.pages)
            
            print(f"📄 Leyendo PDF: {os.path.basename(ruta_pdf)}")
            print(f"📑 Total de páginas: {total_paginas}")
            
            # Determinar rango de páginas
            inicio = pagina_inicio if pagina_inicio is not None else 0
            fin = pagina_fin if pagina_fin is not None else total_paginas
            
            print(f"📖 Extrayendo páginas {inicio + 1} a {fin}...")
            
            # Extraer texto de las páginas seleccionadas
            for i in range(inicio, min(fin, total_paginas)):
                pagina = reader.pages[i]
                texto_completo += pagina.extract_text() + "\n"
            
            print(f"✅ Texto extraído exitosamente: {len(texto_completo)} caracteres\n")
            
    except FileNotFoundError:
        print(f"❌ Error: No se encontró el archivo '{ruta_pdf}'")
        return None
    except Exception as e:
        print(f"❌ Error al leer el PDF: {e}")
        return None
    
    return texto_completo


def analizar_frecuencia_palabras(texto, stopwords, top_n=15):
    """
    Analiza la frecuencia de palabras en el texto y muestra las más y menos repetidas.
    
    Args:
        texto (str): El texto a analizar
        stopwords (set): Conjunto de palabras a excluir
        top_n (int): Número de palabras a mostrar (por defecto 15)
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
    menos_comunes = contador.most_common()[-top_n:][::-1]
    
    # Mostrar resultados
    print("=" * 60)
    print(f"📊 ANÁLISIS DE FRECUENCIA DE PALABRAS")
    print("=" * 60)
    print(f"\nTotal de palabras únicas: {len(contador)}")
    print(f"Total de palabras procesadas: {len(palabras_filtradas)}")
    
    print(f"\n🔥 TOP {len(mas_comunes)} PALABRAS MÁS REPETIDAS:")
    print("-" * 60)
    for i, (palabra, frecuencia) in enumerate(mas_comunes, 1):
        barra = "█" * min(frecuencia, 50)  # Limitar longitud de barra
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
        
        if frecuencia >= 5:
            muy_importantes.append((palabra, frecuencia, porcentaje))
        elif frecuencia >= 3:
            importantes.append((palabra, frecuencia, porcentaje))
        elif frecuencia == 2:
            moderadas.append((palabra, frecuencia, porcentaje))
        else:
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
        for palabra, frec, porc in muy_importantes[:15]:
            print(f"  • {palabra:20s} → {frec:3d} veces ({porc:5.2f}%) 🔥🔥🔥")
    
    if importantes:
        print(f"\n⭐⭐ IMPORTANTES (3-4 apariciones): {len(importantes)} palabras")
        print("-" * 60)
        for palabra, frec, porc in importantes[:15]:
            print(f"  • {palabra:20s} → {frec:3d} veces ({porc:5.2f}%) 🔥🔥")
    
    if moderadas:
        print(f"\n⭐ MODERADAS (2 apariciones): {len(moderadas)} palabras")
        print("-" * 60)
        mostrar = min(10, len(moderadas))
        for palabra, frec, porc in moderadas[:mostrar]:
            print(f"  • {palabra:20s} → {frec:3d} veces ({porc:5.2f}%) 🔥")
        if len(moderadas) > mostrar:
            print(f"  ... y {len(moderadas) - mostrar} palabras más")
    
    if poco_importantes:
        print(f"\n◾ POCO IMPORTANTES (1 aparición): {len(poco_importantes)} palabras")
        print(f"  (Total: {len(poco_importantes)} palabras únicas)")
    
    # Resumen estadístico
    print("\n" + "=" * 60)
    print("📈 RESUMEN DE IMPORTANCIA:")
    print("-" * 60)
    print(f"  ⭐⭐⭐ Muy importantes:    {len(muy_importantes):4d} palabras")
    print(f"  ⭐⭐   Importantes:        {len(importantes):4d} palabras")
    print(f"  ⭐     Moderadas:          {len(moderadas):4d} palabras")
    print(f"  ◾     Poco importantes:   {len(poco_importantes):4d} palabras")
    print("=" * 60)


def crear_nube_palabras(texto, stopwords, ruta_mask=None, titulo="Nube de Palabras del PDF"):
    """
    Crea y muestra una nube de palabras a partir del texto.
    
    Args:
        texto (str): Texto para generar la nube
        stopwords (set): Palabras a excluir
        ruta_mask (str): Ruta a imagen para dar forma a la nube (opcional)
        titulo (str): Título para la visualización
    """
    print(f"\n🎨 Generando nube de palabras...")
    
    # Configuración base
    config = {
        'width': 1200,
        'height': 800,
        'background_color': 'white',
        'stopwords': stopwords,
        'max_words': 100,
        'relative_scaling': 0.5,
        'colormap': 'viridis',
        'min_font_size': 10
    }
    
    # Si hay una imagen mask, cargarla
    if ruta_mask and os.path.exists(ruta_mask):
        try:
            mask = np.array(Image.open(ruta_mask))
            config['mask'] = mask
            config['contour_width'] = 2
            config['contour_color'] = 'steelblue'
            print(f"✅ Usando forma personalizada: {os.path.basename(ruta_mask)}")
        except Exception as e:
            print(f"⚠️  No se pudo cargar la imagen mask: {e}")
            print("   Usando forma rectangular predeterminada")
    
    # Generar nube de palabras
    nube = WordCloud(**config).generate(texto)
    
    # Mostrar la nube
    plt.figure(figsize=(14, 10))
    plt.imshow(nube, interpolation='bilinear')
    plt.axis('off')
    plt.title(titulo, fontsize=20, fontweight='bold', pad=20)
    plt.tight_layout(pad=0)
    print("✅ Nube de palabras generada exitosamente\n")
    plt.show()


# ============================================================================
# PROGRAMA PRINCIPAL
# ============================================================================

if __name__ == "__main__":
    
    print("\n" + "=" * 60)
    print("🔍 ANALIZADOR DE PDF CON NUBE DE PALABRAS")
    print("=" * 60 + "\n")
    
    # ====== CONFIGURACIÓN ======
    # Cambia esta ruta por tu archivo PDF
    ruta_pdf = r"C:\Users\marco\OneDrive\Desktop\Gustav\Libro\Attention is you all need.pdf"
    
    # Páginas a analizar (None = todas)
    pagina_inicio = None  # Primera página (None = desde el inicio)
    pagina_fin = None     # Última página (None = hasta el final)
    
    # Ruta a imagen para dar forma (opcional, None = forma rectangular)
    ruta_imagen_mask = None  # Cambia a la ruta de tu imagen o deja None para forma rectangular
    
    # ====== STOPWORDS PERSONALIZADAS ======
    stopwords = set(STOPWORDS)
    # Stopwords adicionales en inglés
    stopwords.update([
        "the", "a", "an", "and", "or", "but", "in", "on", "at", "to", "for",
        "of", "with", "by", "from", "as", "is", "was", "are", "were", "been",
        "be", "have", "has", "had", "do", "does", "did", "will", "would",
        "could", "should", "may", "might", "must", "can", "this", "that",
        "these", "those", "it", "its", "which", "who", "what", "where",
        "when", "why", "how", "all", "each", "every", "both", "few", "more",
        "most", "other", "some", "such", "no", "nor", "not", "only", "own",
        "same", "so", "than", "too", "very", "also", "just", "using", "used",
        "fig", "figure", "table", "et", "al", "etc", "ie", "eg", "via"
    ])
    
    # ====== EXTRAER TEXTO DEL PDF ======
    texto = extraer_texto_pdf(ruta_pdf, pagina_inicio, pagina_fin)
    
    if texto and len(texto.strip()) > 0:
        
        # ====== ANALIZAR FRECUENCIA ======
        frecuencias = analizar_frecuencia_palabras(texto, stopwords, top_n=15)
        
        # ====== CLASIFICAR IMPORTANCIA ======
        clasificar_importancia_palabras(frecuencias, texto)
        
        # ====== CREAR NUBE DE PALABRAS ======
        titulo = f"Análisis de: {os.path.basename(ruta_pdf)}"
        crear_nube_palabras(texto, stopwords, ruta_imagen_mask, titulo)
        
        print("\n✨ Análisis completado exitosamente ✨\n")
        
    else:
        print("❌ No se pudo extraer texto del PDF o el archivo está vacío.")
