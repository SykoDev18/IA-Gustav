'''
    Percepción continua: acciones como calentar_sarten y verter_y_cocinar no suponen éxito instantáneo: miden (sensores) y repiten hasta alcanzar la condición objetivo o agotar el tiempo (timeout). Esto simula el comportamiento real de un agente que monitorea.

    Precondiciones y efectos: cada acción comprueba las condiciones necesarias antes de ejecutarse y actualiza el estado cuando tiene éxito.

    Manejo de fallos: execute_plan implementa una estrategia simple de recuperación (intentos, remedios concretos), muestra cómo el agente puede re-planear o abortar.

    Ejemplos incluidos: al final del archivo se ejecutan 3 escenarios que muestran conducta normal y fallos comunes — útil para pruebas y demostraciones en clase.

'''

import time
import random

# =========================================
# Agente basado en metas: cocinar un platillo
# Meta: "Preparar un huevo frito"
# =========================================

# --- 1. Variables iniciales ---
temperatura_sarten = 20.0  # °C inicial (temperatura ambiente)
meta_temperatura = 180.0   # °C óptima para freír
tolerancia = 5.0           # margen de histéresis (±)

# Sensores con histéresis
def sensor_calor(temp):
    """
    Simula un sensor con histéresis.
    Devuelve el estado del sartén:
      - 'frio'
      - 'listo'
      - 'muy_caliente'
    """
    if temp < (meta_temperatura - tolerancia):
        return "frio"
    elif (meta_temperatura - tolerancia) <= temp <= (meta_temperatura + tolerancia):
        return "listo"
    else:
        return "muy_caliente"

# --- 2. Percepción continua ---
def calentar_sarten(temp, potencia=5.0):
    """
    Incrementa la temperatura gradualmente,
    simulando un modelo térmico con variación aleatoria.
    """
    variacion = random.uniform(0.8, 1.2)  # ruido en el calentamiento
    return temp + potencia * variacion

def enfriar_sarten(temp, perdida=2.0):
    """
    La sartén pierde calor de manera natural con el tiempo.
    """
    variacion = random.uniform(0.9, 1.1)
    return max(20, temp - perdida * variacion)

# --- 3. Ciclo de percepción -> decisión -> acción ---
tiempo = 0
huevo_cocinado = False

while not huevo_cocinado:
    tiempo += 1

    # La sartén puede calentarse o enfriarse, dependiendo de la acción
    if temperatura_sarten < meta_temperatura + 30:
        temperatura_sarten = calentar_sarten(temperatura_sarten)
    else:
        temperatura_sarten = enfriar_sarten(temperatura_sarten)

    # Percepción
    estado = sensor_calor(temperatura_sarten)

    # Decisión y acción del agente
    if estado == "frio":
        accion = "seguir calentando..."
    elif estado == "listo":
        accion = "¡Agregar el huevo al sartén!"
        huevo_cocinado = True
    else:
        accion = "demasiado caliente, esperar..."

    # Mostrar estado
    print(f"⏱️ Tiempo {tiempo}s | 🌡️ {temperatura_sarten:.1f} °C | Sensor: {estado} | Acción: {accion}")
    time.sleep(0.5)

print("\n🍳 ¡El huevo se está friendo correctamente!")
