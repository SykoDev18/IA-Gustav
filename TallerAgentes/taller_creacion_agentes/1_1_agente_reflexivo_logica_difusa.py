'''
    pip install scikit-fuzzy
    
'''


import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
import random
import matplotlib.pyplot as plt

# 1. Variables difusas
temperatura = ctrl.Antecedent(np.arange(0, 41, 1), 'temperatura')
aire = ctrl.Consequent(np.arange(0, 101, 1), 'aire')

# 2. Funciones de membresía
temperatura['frio'] = fuzz.trapmf(temperatura.universe, [0, 0, 10, 15])
temperatura['templado'] = fuzz.trimf(temperatura.universe, [10, 20, 25])
temperatura['calido'] = fuzz.trapmf(temperatura.universe, [20, 25, 40, 40])

aire['bajo'] = fuzz.trapmf(aire.universe, [0, 0, 20, 40])
aire['medio'] = fuzz.trimf(aire.universe, [30, 50, 70])
aire['alto'] = fuzz.trapmf(aire.universe, [60, 80, 100, 100])

# 3. Reglas difusas
regla1 = ctrl.Rule(temperatura['frio'], aire['bajo'])
regla2 = ctrl.Rule(temperatura['templado'], aire['medio'])
regla3 = ctrl.Rule(temperatura['calido'], aire['alto'])

# 4. Sistema de control
control_aire = ctrl.ControlSystem([regla1, regla2, regla3])
simulador = ctrl.ControlSystemSimulation(control_aire)

# 5. Entrada de temperatura aleatoria
temp_input = random.randint(0, 40)
simulador.input['temperatura'] = temp_input
simulador.compute()

valor_aire = simulador.output['aire']

print(f"🌡️ Temperatura sensada: {temp_input} °C")
print(f"❄️ Potencia del aire acondicionado: {valor_aire:.2f} %")

# 6. Mostrar resultado en un solo plot
aire.view(sim=simulador)
plt.title(f"Grado de pertenencia del aire acondicionado\npara temperatura = {temp_input}°C")
plt.show()
