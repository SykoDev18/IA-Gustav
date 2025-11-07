

texto = "La inteligencia artificial está cambiando el mundo."
palabras = texto.lower().split()
frecuencias = {p: palabras.count(p) for 
p in palabras}
print(frecuencias)
