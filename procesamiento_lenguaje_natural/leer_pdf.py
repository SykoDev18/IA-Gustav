'''
    pip install PyPDF2

'''

import PyPDF2

# Abrir el archivo PDF en modo lectura binaria
with open("C:\\Users\\marco\\OneDrive\\Desktop\\Gustav\\Libro\\Attention is you all need.pdf", "rb") as file:
    reader = PyPDF2.PdfReader(file)
    
    # Obtener la primera página (índice 0)
    first_page = reader.pages[0]
    
    # Extraer el texto
    text = first_page.extract_text()
    
    # Guardarlo en un string
    contenido = str(text)

print(contenido)
