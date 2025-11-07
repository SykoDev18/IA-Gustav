'''
    pip install duckduckgo-search

'''

from duckduckgo_search import DDGS

def buscar_enlaces(palabra_clave, num_enlaces=20):
    with DDGS() as ddgs:
        resultados = ddgs.text(palabra_clave, region='es-es', safesearch='moderate', max_results=num_enlaces)
        enlaces = [resultado['href'] for resultado in resultados]
    return enlaces

if __name__ == "__main__":
    palabra = input("🔎 Escribe una palabra para buscar: ")
    enlaces = buscar_enlaces(palabra)
    print(f"\n🔗 Enlaces encontrados para '{palabra}':\n")
    for enlace in enlaces:
        print(enlace)
