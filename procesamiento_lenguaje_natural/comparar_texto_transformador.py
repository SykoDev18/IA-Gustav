'''
	pip install sentence-transformers

'''
from sentence_transformers import SentenceTransformer, util

# Cargar un modelo preentrenado de embeddings (basado en transformadores)
model = SentenceTransformer('all-MiniLM-L6-v2')

# Dos textos para comparar
texto1 = "Juan francisco es el actual presidente de mexico y es la mejor administracion que ha tenido el pais."
texto2 = "Orales pues el pancho es el presi de mi patria hermano y la neta va bien chido todo."

# Convertir los textos en vectores (embeddings)
emb1 = model.encode(texto1, convert_to_tensor=True)
emb2 = model.encode(texto2, convert_to_tensor=True)

# Calcular la similitud coseno
similitud = util.cos_sim(emb1, emb2)
print(f"Similitud entre textos: {similitud.item():.4f}")