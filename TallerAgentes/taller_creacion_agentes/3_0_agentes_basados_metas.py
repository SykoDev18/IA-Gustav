"""
Agente basado en metas con percepción continua (ejemplo: preparar un omelette).
Comentarios extensos explican cada parte y se muestran 3 escenarios de ejemplo:
  - Escenario 1: condiciones normales (éxito).
  - Escenario 2: faltan huevos (falla precondición).
  - Escenario 3: falla de estufa (falla durante el calentamiento).
"""

import random
import time
from copy import deepcopy

# -------------------------
#  Helpers / Sensores
# -------------------------

def sense_pan_temp(state):
    """
    Simula la lectura de un sensor de temperatura de la sartén.
    Devuelve la temperatura actual con pequeño ruido.
    """
    noise = random.uniform(-0.8, 0.8)   # ruido de sensor
    return max(0.0, state["pan_temp"] + noise)

def apply_heat_to_pan(state, power=1.0):
    """
    Simula el efecto de encender la estufa sobre la sartén.
    power: factor de potencia (0.0..1.0). Retorna el incremento aplicado.
    - Si state['stove_ok'] es False, la estufa no genera calor (falla).
    - El incremento es aleatorio (para simular realismo).
    """
    if not state.get("stove_ok", True):
        return 0.0  # falla: no se genera calor

    # incremento proporcional a power, con aleatoriedad
    incremento = random.uniform(5, 25) * power
    state["pan_temp"] += incremento
    return incremento

# -------------------------
#  Acciones (operadores)
# -------------------------

def batir_huevos(n, state, delay=0.6):
    """
    Acción: batir n huevos.
    Precondición: 'huevos' >= n
    Efecto: reduce huevos y fija 'mezcla_lista' = True
    """
    print("➡️ Acción: batir_huevos(", n, ")")
    if state["huevos"] < n:
        print("   ❌ Error: no hay suficientes huevos.")
        return False

    # Simulación de la acción con percepción mínima (se podría medir consistencia)
    print("   🔄 Batiedo huevos...")
    time.sleep(delay)
    state["huevos"] -= n
    state["mezcla_lista"] = True
    print("   ✅ Mezcla lista.")
    return True

def calentar_sarten(state, target_temp=180.0, timeout_s=8, power=1.0, poll_interval=0.4):
    """
    Acción: calentar sartén hasta target_temp (°C), usando percepción continua.
    - Se chequea sense_pan_temp() repetidamente hasta alcanzar target o timeout.
    - Si la sartén está sucia ('pan_clean' = False) falla inmediatamente.
    - Devuelve True si se alcanza la temperatura, False si falla (incluye timeout).
    """
    print(f"➡️ Acción: calentar_sarten (meta {target_temp}°C)")
    if not state.get("pan_clean", True):
        print("   ❌ Error: la sartén está sucia.")
        return False

    start = time.time()
    while True:
        current = sense_pan_temp(state)
        print(f"   🌡️ Lectura sensor: {current:.1f} °C")
        if current >= target_temp:
            print("   ✅ Sartén alcanzó temperatura objetivo.")
            return True

        if time.time() - start > timeout_s:
            print("   ⚠️ Timeout: no se alcanzó la temperatura objetivo.")
            return False

        # aplicar calor (actuador) e ir percibiendo
        incremento = apply_heat_to_pan(state, power=power)
        if incremento == 0.0:
            # la estufa no está funcionando: fallo de actuador
            print("   ❌ Falla: la estufa no genera calor.")
            return False

        print(f"   🔥 Se agregó ~{incremento:.1f} °C (simulado) — esperando {poll_interval}s")
        time.sleep(poll_interval)

def verter_y_cocinar(state, cook_goal=100, step_delay=0.5):
    """
    Acción: verter mezcla y cocinar hasta que el omelette alcance cook_goal (%).
    - Precondiciones: mezcla_lista == True y sartén suficientemente caliente.
    - Simulación con percepción continua (progreso de cocción).
    """
    print("➡️ Acción: verter_y_cocinar()")
    if not state.get("mezcla_lista", False):
        print("   ❌ Error: no hay mezcla lista.")
        return False

    # Se pide una sartén suficientemente caliente para empezar (ej. >= 150°C)
    pan_temp = sense_pan_temp(state)
    if pan_temp < 150:
        print(f"   ❌ Error: sartén fría ({pan_temp:.1f} °C). Necesita >=150 °C.")
        return False

    # Simulación de cocción con percepción (medimos progreso)
    progreso = 0
    while progreso < cook_goal:
        incremento = random.randint(20, 40)
        progreso += incremento
        progreso = min(progreso, cook_goal)
        print(f"   ⏳ Cocinando... {progreso}%")
        time.sleep(step_delay)

    state["omelette_ready"] = True
    print("   ✅ Omelette cocinado.")
    return True

def servir(state):
    """
    Acción: servir el omelette al plato.
    Precondición: omelette_ready == True
    Efecto: omelette_served = True
    """
    print("➡️ Acción: servir()")
    if not state.get("omelette_ready", False):
        print("   ❌ Error: el omelette no está listo.")
        return False
    state["omelette_served"] = True
    print("   🍽️ Omelette servido. ¡Buen provecho!")
    return True

# -------------------------
#  Planificador + ejecutor
# -------------------------

def execute_plan(plan, state, retries=1):
    """
    Ejecuta una lista de acciones (plan). Cada paso es una función que recibe state.
    Si una acción falla, se intentan 'retries' reintentos simples (p. ej., reintentar calentar).
    Devuelve True si todo el plan finaliza con éxito, False si se aborta.
    """
    for step_fn in plan:
        success = step_fn(state)
        if success:
            continue

        # Manejo simple de fallos/rescate:
        handled = False
        for attempt in range(retries):
            print(f"   🔁 Intento de recuperación #{attempt+1} para la acción fallida...")
            # Ejemplo de remedio específico para fallos conocidos:
            # - Si sartén sucia, intentar limpiar.
            # - Si falla estufa, intentar reactivar (simulado).
            if not state.get("pan_clean", True):
                print("   🧽 Remedio: limpiar la sartén.")
                state["pan_clean"] = True
                handled = True
            elif not state.get("stove_ok", True):
                # intentar "reparar" la estufa (simulado aleatorio)
                repaired = random.random() < 0.5
                state["stove_ok"] = repaired
                print("   🔧 Intento de reparar estufa:", "OK" if repaired else "FALLA")
                handled = repaired
            else:
                # acción falló por precondición (ej. falta de huevos) — aquí no hay remedio automático
                handled = False

            if handled:
                # intentar nuevamente la acción actual
                print("   ↩️ Reintentando la acción...")
                success = step_fn(state)
                if success:
                    break

        if not success:
            print("   ❌ No se pudo recuperar la acción. Abortando plan.")
            return False

    return True

# -------------------------
#  Estado inicial por defecto (función util)
# -------------------------

def default_state():
    """
    Devuelve un estado inicial por defecto para las simulaciones.
    Campos:
      - huevos: número de huevos disponibles
      - aceite: si hay aceite
      - pan_clean: sartén limpia o no
      - pan_temp: temperatura actual de la sartén (°C)
      - mezcla_lista: si la mezcla está lista
      - omelette_ready: si ya está cocinado
      - omelette_served: si se sirvió
      - stove_ok: si la estufa funciona
    """
    return {
        "huevos": 2,
        "aceite": True,
        "pan_clean": True,
        "pan_temp": 25.0,   # temperatura ambiente inicial
        "mezcla_lista": False,
        "omelette_ready": False,
        "omelette_served": False,
        "stove_ok": True
    }

# -------------------------
#  Ejemplos / escenarios
# -------------------------

def run_scenario(name, init_state):
    """
    Ejecuta el plan completo para un escenario dado y muestra resultados.
    """
    print("\n" + "="*60)
    print(f"Escenario: {name}")
    print("- Estado inicial:")
    for k, v in init_state.items():
        print(f"  - {k}: {v}")
    print("-" * 60)

    # Plan: batir -> calentar -> verter y cocinar -> servir
    plan = [
        lambda s: batir_huevos(2, s),
        calentar_sarten,
        verter_y_cocinar,
        servir
    ]

    state = deepcopy(init_state)  # trabajamos con copia para no mutar el original
    success = execute_plan(plan, state, retries=2)

    print("-" * 60)
    print("Resultado final del escenario:", "ÉXITO" if success else "FALLIDO")
    for k, v in state.items():
        print(f"  - {k}: {v}")
    print("="*60 + "\n")
    return state

if __name__ == "__main__":
    # 1) Escenario normal (éxito esperado)
    normal = default_state()
    run_scenario("Condiciones normales", normal)

    # 2) Escenario: faltan huevos (fallará en batir)
    no_huevos = default_state()
    no_huevos["huevos"] = 0
    run_scenario("Faltan huevos (precondición)", no_huevos)

    # 3) Escenario: falla de la estufa (fallo durante calentamiento)
    stove_fail = default_state()
    stove_fail["stove_ok"] = False
    run_scenario("Falla de estufa (actuador)", stove_fail)
