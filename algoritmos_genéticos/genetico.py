#!/usr/bin/env python3

'''
    pip install pygad

    source venv/bin/activate 

    Se busca encontrar un conjunto de pesos (genes) que, 
    al multiplicarlos por una lista de entradas y sumarlos, 
    den un valor lo más cercano posible al output deseado (32).

    output=(2.0⋅0.4)+(1.5⋅1)+(0.0⋅0)+(3.8⋅7)+(2.9⋅8)≈ 32
    

    Este script:

        Busca un conjunto de pesos (genes) que multiplicados por [0.4, 1, 0, 7, 8] den ~32.

        Usa un algoritmo genético (selección, cruce, mutación) para optimizar los pesos.

        La función de fitness premia soluciones más cercanas a 32.

        Tras varias generaciones, encuentra una combinación de pesos que resuelve el problema.

'''

import pygad
import numpy as np
import matplotlib.pyplot as plt

# Entradas y salida deseada
inputs = [0.4, 1, 0, 7, 8]
desired_output = 32

# Guardaremos el mejor fitness de cada generación
best_fitness_per_gen = []

# Función de aptitud
def fitness_func(ga_instance, solution, solution_idx):
    """
    Calcula el fitness de una solución.
    - solution: vector de genes (pesos)
    - solution_idx: índice de la solución en la población
    - ga_instance: instancia del GA
    """
    output = np.sum(solution * inputs)
    fitness = 1.0 / (np.abs(output - desired_output) + 0.000001)
    return fitness

# Callback que se ejecuta al final de cada generación
def on_generation(ga_instance):
    """
    Permite acciones en cada generación:
    - Imprime la operación de la mejor solución
    - Guarda el mejor fitness para graficar
    """
    # Mejor fitness de la generación
    best_fitness = np.max(ga_instance.last_generation_fitness)
    best_idx = np.argmax(ga_instance.last_generation_fitness)
    best_solution = ga_instance.population[best_idx]
    
    # Guardar fitness para la gráfica
    best_fitness_per_gen.append(best_fitness)
    
    # Mostrar operación de los pesos multiplicados por entradas
    terms = [f"({round(w,3)} * {x})" for w, x in zip(best_solution, inputs)]
    operation_str = " + ".join(terms)
    result = np.sum(best_solution * inputs)
    print(f"Gen {ga_instance.generations_completed}: {operation_str} = {result:.3f}, Fitness = {best_fitness:.6f}")

# Instancia del GA
ga_instance = pygad.GA(
    num_generations=50,      # generaciones a ejecutar
    sol_per_pop=10,           # soluciones en cada población
    num_genes=len(inputs),    # número de genes (5, uno por cada input)soluciones en cada población
    num_parents_mating=2,     # cuántos padres generan hijos
    fitness_func=fitness_func,# función objetivo
    mutation_type="random",   # mutación aleatoria
    mutation_probability=0.6,  # probabilidad de mutar un gen
    on_generation=on_generation # Callback que se ejecuta al final de cada generación
)

# Ejecutar GA
ga_instance.run()

# Mejor solución final
solution, solution_fitness, _ = ga_instance.best_solution()
print("\n📌 Mejor solución final encontrada:")
print("Genes (pesos):", solution)
print("Fitness:", solution_fitness)
result = np.sum(solution * inputs)
print("Resultado obtenido:", result)
print("Resultado deseado:", desired_output)

# Mostrar la operación final paso a paso
terms = [f"({round(w,3)} * {x})" for w, x in zip(solution, inputs)]
operation_str = " + ".join(terms)
print(f"Entrada: {inputs}")
print("🧮 Operación detallada final:")
print(f"{operation_str} = {result:.3f}")

# --- Graficar evolución del fitness ---
plt.figure(figsize=(8,5))
plt.plot(best_fitness_per_gen, marker='o')
plt.xlabel("Generación")
plt.ylabel("Mejor Fitness")
plt.title("Evolución del mejor fitness por generación")
plt.grid(True)
plt.show()

