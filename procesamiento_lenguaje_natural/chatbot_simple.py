'''
    Ejemplos de ejecución:

        ¿Qué quieres saber? R = hola
        ¡Hola! Soy un agente simple.

        ¿Qué quieres saber? R = clima
        No puedo saber el clima, pero imagina que hace sol.

        ¿Qué quieres saber? R = perro
        No entendí tu mensaje: 'perro'. Intenta con: hola, clima, adios o escribe 'salir' para terminar.

        ¿Qué quieres saber? R = salir
        Saliendo del agente. ¡Adiós!
        
'''


def agente_basico(mensaje):
    reglas = {
        "hola": "¡Hola! Soy un agente simple.",
        "clima": "No puedo saber el clima, pero imagina que hace sol.",
        "adios": "¡Hasta luego!"
    }
    
    respuesta = reglas.get(mensaje.lower())
    if respuesta:
        return respuesta
    else:
        return f"No entendí tu mensaje: '{mensaje}'. Intenta con: {', '.join(reglas.keys())} o escribe 'salir' para terminar."


while True:
    entrada = input("¿Qué quieres saber? R = ")
    if entrada.lower() == "salir":
        print("Saliendo del agente. ¡Adiós!")
        break
    print(agente_basico(entrada))
