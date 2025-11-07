# requirements:
# pip install transformers datasets torch sentencepiece tiktoken (opcional para token counting)


'''
    En el procesamiento de lenguaje natural (PLN), un chunk (del inglés fragmento o trozo) es una unidad o segmento de texto en que se divide un documento grande para facilitar su análisis o procesamiento.

        *  Definición formal:

        Un chunk es una porción continua de texto (por ejemplo, un conjunto de frases o párrafos) que se trata como una unidad independiente durante una tarea de PLN, como resumen, clasificación o generación de texto.

        *  ¿Por qué se usa?

        Los modelos de lenguaje, como los transformadores (Transformers), tienen un límite máximo de tokens (por ejemplo, 512, 1024 o 4096 tokens).
        Por ello, cuando un documento es muy largo, se divide en varios chunks que el modelo puede procesar uno por uno.

        *  Tipos comunes de chunking

        Por número de palabras o tokens:
        Ejemplo: dividir un texto cada 400 palabras o cada 512 tokens.

        Por estructura lógica:
        Ejemplo: un chunk = un párrafo, una sección de un informe, o un capítulo de un libro.

        Con solapamiento (overlapping):
        Para no perder contexto entre fragmentos, los chunks se solapan parcialmente.
        Ejemplo: chunk 1 = frases 1-10, chunk 2 = frases 8-18.

        *  Ejemplo

        Supón que tienes un informe técnico de 10 000 palabras.
        Si el modelo solo puede procesar 1 000 palabras a la vez, podrías dividirlo así:

        Chunk   Rango de palabras   Contenido aproximado
        1   1 – 1 000               Introducción y objetivos
        2   900 – 1 900             Metodología (inicio)
        3   1 800 – 2 800           Resultados parciales
        …   …   …

        Cada chunk se resume o analiza de forma independiente, y luego sus resultados se combinan.

        *  En resumen:

            Un chunk es un fragmento de texto continuo, diseñado para que el modelo de lenguaje pueda procesarlo sin superar su límite de contexto, preservando la coherencia entre secciones largas.
'''

from transformers import pipeline
import math
import textwrap

# -------------- configuración --------------
MODEL_NAME = "facebook/bart-large-cnn"  # cambio posible a "google/t5-base" o modelos long-context
SUMMARY_MAX_TOKENS = 150   # tokens de salida por chunk
CHUNK_WORDS = 400          # aproximación simple: chunk en ~400 palabras
DEVICE = 0                 # -1 para CPU, 0 para GPU si está disponible

# -------------- cargar pipeline --------------
summarizer = pipeline("summarization", model=MODEL_NAME, device=DEVICE)

# -------------- funciones utilitarias --------------
def split_into_chunks(text, words_per_chunk=CHUNK_WORDS):
    words = text.split()
    chunks = []
    for i in range(0, len(words), words_per_chunk):
        chunk = " ".join(words[i:i+words_per_chunk])
        chunks.append(chunk)
    return chunks

def summarize_chunk(chunk):
    # Ajusta parámetros generation según sea necesario: max_new_tokens, min_length, do_sample, temperature...
    out = summarizer(chunk, max_length=SUMMARY_MAX_TOKENS, min_length=40, do_sample=False)
    return out[0]["summary_text"]

def generate_report_from_text(full_text, title="Informe automático"):
    chunks = split_into_chunks(full_text)
    print(f"[info] {len(chunks)} chunks creados")
    chunk_summaries = []
    for i, c in enumerate(chunks, 1):
        s = summarize_chunk(c)
        print(f"[chunk {i}] resumen ({len(s.split())} palabras)")
        chunk_summaries.append(s)

    # Opcional: concatenar resúmenes y volver a resumir para coherencia global
    concat = "\n\n".join(chunk_summaries)
    print("[info] generando síntesis final...")
    final_summary = summarizer(concat, max_length=300, min_length=80, do_sample=False)[0]["summary_text"]

    # Construir plantilla simple de informe
    report = textwrap.dedent(f"""
    {title}
    ======================

    Resumen Ejecutivo:
    {final_summary}

    Secciones (resúmenes originales por chunk):
    ----------------------
    """)
    for i, s in enumerate(chunk_summaries, 1):
        report += f"\nSección {i}:\n{s}\n"

    return report

# -------------- uso --------------
if __name__ == "__main__":
    # ejemplo: cargar un archivo largo
    with open("documento_largo.txt", "r", encoding="utf-8") as f:
        texto = f.read()

    informe = generate_report_from_text(texto, title="Informe: Inspección técnica")
    with open("informe_generado.txt", "w", encoding="utf-8") as outf:
        outf.write(informe)
    print("[ok] Informe guardado en informe_generado.txt")
