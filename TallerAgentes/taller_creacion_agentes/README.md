# Taller de creación de agentes

En esta carpeta se incluyen dos ejercicios que ejemplifican el uso de agentes cooperando para resolver tareas.

## Requisitos generales

- Python 3.8 o superior.
- Dependencias listadas en `requirements.txt` para la Actividad 2 (solo necesarias si vas a ejecutarla).

Para instalar las dependencias dentro de un entorno virtual, puedes ejecutar:

```pwsh
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

La primera vez que ejecutes la Actividad 2 se descargará el modelo de transformadores desde Hugging Face, por lo que necesitarás conexión a Internet.

## Actividad 1 · Piedra, papel o tijeras

Este ejercicio crea dos agentes que juegan una ronda de "piedra, papel o tijeras":

- **Agente 1** recibe la jugada escrita por la persona usuaria.
- **Agente 2** genera su jugada de forma aleatoria.
- La jugada del Agente 2 se envía al Agente 1 para que pueda anunciar el resultado.

### Cómo ejecutar la actividad 1

```pwsh
python .\actividad1_rps.py
```

Sigue las instrucciones en pantalla para introducir tu jugada y consulta el resultado de la ronda.

## Actividad 2 · Clasificación de PDF y búsqueda de enlaces

Dos agentes colaboran para analizar la primera página de un PDF y recuperar enlaces relacionados:

- **Agente 1** solicita la ruta del PDF, extrae el texto de la primera página y envía el contenido a su compañero.
- **Agente 2** emplea un modelo basado en transformadores para identificar la temática (economía, política, deportes, tecnología o salud) y realiza una búsqueda en Internet, devolviendo los primeros 10 enlaces al Agente 1.

### Cómo ejecutar la actividad 2

```pwsh
python .\actividad2_pdf_agents.py
```

Ten a mano un PDF cuya temática sea una de las categorías indicadas. El script te pedirá la ruta del archivo y, al finalizar, mostrará la temática estimada junto con los enlaces recomendados.
