'''
    pip install spacy

    Descargar estos modelos:
    
        python -m spacy download en_core_web_sm   # modelo en inglés
        python -m spacy download es_core_news_sm  # modelo en español

'''
import spacy

# Cargar modelo en español
nlp = spacy.load("es_core_news_sm")

texto = "Microsoft fue fundada por Bill Gates y Paul Allen en Albuquerque, Nuevo México."

doc = nlp(texto)

for ent in doc.ents:
    print(ent.text, ent.label_)
