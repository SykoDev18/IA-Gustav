import re
import random
import string
import csv

def generar_texto_aleatorio(num_correos=10, num_numeros=10, longitud_texto=500):
    # Generar palabras aleatorias
    palabras = [''.join(random.choices(string.ascii_lowercase, k=random.randint(3, 8))) for _ in range(100)]
    
    # Generar correos electrónicos aleatorios
    correos = [f"usuario{random.randint(1, 1000)}@dominio{random.randint(1, 10)}.com" for _ in range(num_correos)]
    
    # Generar números aleatorios
    numeros = [str(random.randint(1000, 999999)) for _ in range(num_numeros)]
    
    # Mezclar todo en un texto
    elementos = palabras + correos + numeros
    random.shuffle(elementos)
    texto = ' '.join(elementos)
    
    # Ajustar longitud si es necesario
    if len(texto) > longitud_texto:
        texto = texto[:longitud_texto]
    
    return texto

# Generar texto
texto = generar_texto_aleatorio()

# Buscar correos electrónicos
correos_encontrados = re.findall(r'\S+@\S+', texto)

# Buscar números
numeros_encontrados = re.findall(r'\d+', texto)

# Guardar en CSV
with open('resultados.csv', 'w', newline='', encoding='utf-8') as csvfile:
    fieldnames = ['tipo', 'valor']
    writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
    writer.writeheader()
    
    for correo in correos_encontrados:
        writer.writerow({'tipo': 'correo', 'valor': correo})
    
    for numero in numeros_encontrados:
        writer.writerow({'tipo': 'numero', 'valor': numero})

print("Texto generado:")
print(texto)
print("\nCorreos encontrados:", correos_encontrados)
print("Números encontrados:", numeros_encontrados)
print("\nResultados guardados en resultados.csv")

#python -m spacy download es_core_news_sm