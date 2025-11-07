#!/usr/bin/env python3


'''
	1. Universo de discurso

	Entrada (estatura en cm): 140 – 200

	Salida (categoría de estatura): etiquetas Baja, Media, Alta

	2. Conjuntos difusos

	Entrada (estatura):

	Baja → triangular [140, 150, 165]

	Media → trapezoidal [160, 170, 180, 185]

	Alta → triangular [180, 200, 200]

	Salida (categoría):

	Baja → triangular [0, 0, 4]

	Media → triangular [3, 5, 7]

	Alta → triangular [6, 10, 10]

	3. Reglas difusas

	SI la estatura es Baja → categoría = Baja

	SI la estatura es Media → categoría = Media

	SI la estatura es Alta → categoría = Alta
'''

import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
import matplotlib.pyplot as plt

# Variable de entrada
estatura = ctrl.Antecedent(np.arange(140, 201, 1), 'Estatura (cm)')

# Variable de salida (categoría lingüística)
categoria = ctrl.Consequent(np.arange(0, 11, 1), 'Categoría')

# Funciones de pertenencia para estatura
estatura['Baja'] = fuzz.trimf(estatura.universe, [140, 150, 165])
estatura['Media'] = fuzz.trapmf(estatura.universe, [160, 170, 180, 185])
estatura['Alta'] = fuzz.trimf(estatura.universe, [180, 200, 200])

# Funciones de pertenencia para categoría (lingüísticas)
categoria['Baja'] = fuzz.trimf(categoria.universe, [0, 0, 4])
categoria['Media'] = fuzz.trimf(categoria.universe, [3, 5, 7])
categoria['Alta'] = fuzz.trimf(categoria.universe, [6, 10, 10])

# Reglas
regla1 = ctrl.Rule(estatura['Baja'], categoria['Baja'])
regla2 = ctrl.Rule(estatura['Media'], categoria['Media'])
regla3 = ctrl.Rule(estatura['Alta'], categoria['Alta'])

# Sistema difuso
sistema_ctrl = ctrl.ControlSystem([regla1, regla2, regla3])
sistema = ctrl.ControlSystemSimulation(sistema_ctrl)

# Ejemplo: probar una estatura de N cm
medida = 183
sistema.input['Estatura (cm)'] = medida
sistema.compute()

print(f"Para {medida} cm, la categoría lingüística es ≈ {sistema.output['Categoría']:.2f}")

# ------------------------
# Graficar funciones de pertenencia
# ------------------------

# Gráfico de la entrada (Estatura)
estatura.view()

# Gráfico de la salida (Categoría)
categoria.view()

# Gráfico con la simulación para N cm
categoria.view(sim=sistema)

plt.show()
