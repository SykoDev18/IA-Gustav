import spacy
nlp = spacy.load("es_core_news_md")
doc1 = nlp("La carcacha es muy lenta")
doc2 = nlp("El auto es lento")
print(doc1.similarity(doc2))