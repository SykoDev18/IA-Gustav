#!/usr/bin/env python3


'''
	Ejemplo: Clasificación difusa de la edad
	1. Definir el universo de discurso

	Edad: 0 a 100 años

	Etapa de vida (salida): 0 a 10 (donde valores bajos significan "bajo riesgo" o "joven", y valores altos "alto riesgo" o "vejez").

	2. Conjuntos difusos de entrada (Edad)

	Joven: 0 – 30 (función triangular)

	Adulto: 20 – 60 (función trapezoidal)

	Mayor: 50 – 100 (función trapezoidal)

	3. Conjuntos difusos de salida (Etapa de vida o Riesgo)

	Bajo

	Medio

	Alto

	4. Reglas difusas

	SI la edad es Joven ENTONCES el riesgo es Bajo

	SI la edad es Adulto ENTONCES el riesgo es Medio

	SI la edad es Mayor ENTONCES el riesgo es Alto
'''

import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
import matplotlib.pyplot as plt

# Variables difusas
edad = ctrl.Antecedent(np.arange(0, 101, 1), 'edad')
riesgo = ctrl.Consequent(np.arange(0, 11, 1), 'riesgo')

# Funciones de pertenencia para "edad"
edad['joven'] = fuzz.trimf(edad.universe, [0, 0, 30])
edad['adulto'] = fuzz.trapmf(edad.universe, [20, 30, 50, 60])
edad['mayor'] = fuzz.trapmf(edad.universe, [50, 60, 100, 100])

# Funciones de pertenencia para "riesgo"
riesgo['bajo'] = fuzz.trimf(riesgo.universe, [0, 0, 4])
riesgo['medio'] = fuzz.trimf(riesgo.universe, [3, 5, 7])
riesgo['alto'] = fuzz.trimf(riesgo.universe, [6, 10, 10])

# Reglas difusas
regla1 = ctrl.Rule(edad['joven'], riesgo['bajo'])
regla2 = ctrl.Rule(edad['adulto'], riesgo['medio'])
regla3 = ctrl.Rule(edad['mayor'], riesgo['alto'])

# Sistema de control
sistema_ctrl = ctrl.ControlSystem([regla1, regla2, regla3])
sistema = ctrl.ControlSystemSimulation(sistema_ctrl)

# Ejemplo: calcular riesgo para una edad dada
sistema.input['edad'] = 45
sistema.compute()

print(f"Para 45 años, el riesgo calculado es: {sistema.output['riesgo']:.2f}")

# ------------------------
# Gráficas
# ------------------------

# Graficar funciones de pertenencia de la entrada (Edad)
edad.view()

# Graficar funciones de pertenencia de la salida (Riesgo)
riesgo.view()

# Graficar el resultado con la simulación para edad=45
riesgo.view(sim=sistema)

plt.show()

