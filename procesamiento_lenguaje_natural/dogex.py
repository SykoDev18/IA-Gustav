import re
texto = "Mi correo es alumno123@uaeh.edu.mx y mi matrícula es 20250123."
palabras_clave = re.findall(r"\b(feliz|dia|correo|nombre)", texto)
print(palabras_clave)