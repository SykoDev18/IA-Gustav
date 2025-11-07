#!/usr/bin/env python3

'''
    Algoritmo Genético para Maximizar Valor Binario
    
    Este script utiliza un algoritmo genético para encontrar el cromosoma
    binario de 6 genes que representa el mayor valor decimal posible.
    
    Objetivo: Encontrar la combinación [1, 1, 1, 1, 1, 1] = 63 (decimal)
    
    El cromosoma binario se interpreta como:
    [b5, b4, b3, b2, b1, b0] = b5*2^5 + b4*2^4 + b3*2^3 + b2*2^2 + b1*2^1 + b0*2^0
'''

import pygad
import numpy as np

# --- Parámetros del problema ---
num_genes = 6        # Cada cromosoma tiene 6 genes
sol_per_pop = 5      # Población de 5 cromosomas
num_generations = 10 # Número de generaciones
num_parents = 2      # Padres que se cruzan

# --- Función de fitness ---
def fitness_func(ga_instance, solution, solution_idx):
    """
    Convierte el cromosoma binario a su valor decimal equivalente.
    
    Args:
        ga_instance: Instancia del algoritmo genético
        solution: Cromosoma (lista de 0s y 1s)
        solution_idx: Índice de la solución en la población
    
    Returns:
        fitness: Valor decimal del cromosoma binario
    
    Ejemplo:
        [1, 0, 1, 1, 0, 1] = 1*32 + 0*16 + 1*8 + 1*4 + 0*2 + 1*1 = 45
    """
    # Convertir el cromosoma binario a decimal
    # Cada posición representa una potencia de 2 (de izquierda a derecha: 2^5, 2^4, ..., 2^0)
    potencias = [2**i for i in range(num_genes-1, -1, -1)]  # [32, 16, 8, 4, 2, 1]
    valor_decimal = np.sum(solution * potencias)
    
    return valor_decimal

# --- Callback por generación ---
def on_generation(ga_instance):
    """
    Imprime el progreso del algoritmo en cada generación.
    """
    # Obtener la mejor solución de la generación actual
    best_fitness = np.max(ga_instance.last_generation_fitness)
    best_idx = np.argmax(ga_instance.last_generation_fitness)
    best_solution = ga_instance.population[best_idx]
    
    print(f"Generación {ga_instance.generations_completed}: "
          f"Mejor cromosoma = {best_solution.astype(int)} -> "
          f"Valor decimal = {int(best_fitness)}")

# --- Crear instancia del Algoritmo Genético ---
ga_instance = pygad.GA(
    num_generations=num_generations,
    num_parents_mating=num_parents,
    fitness_func=fitness_func,
    sol_per_pop=sol_per_pop,
    num_genes=num_genes,
    gene_space=[0, 1],           # Genes binarios: solo 0 o 1
    mutation_type="random",      # Tipo de mutación aleatoria
    mutation_probability=0.2,    # 20% de probabilidad de mutación por gen
    on_generation=on_generation  # Callback para mostrar progreso
)

# --- Ejecutar el Algoritmo Genético ---
print("🧬 Iniciando Algoritmo Genético para maximizar valor binario...")
print("=" * 70)
ga_instance.run()

# --- Obtener y mostrar la mejor solución ---
solution, solution_fitness, _ = ga_instance.best_solution()

print("\n" + "=" * 70)
print("📌 RESULTADOS FINALES")
print("=" * 70)
print(f"Mejor cromosoma encontrado: {solution.astype(int)}")
print(f"Fitness (valor decimal): {int(solution_fitness)}")
print()

# Mostrar la conversión detallada del binario a decimal
print("🧮 Conversión binaria detallada:")
potencias = [2**i for i in range(num_genes-1, -1, -1)]
terminos = []
for i, (gen, pot) in enumerate(zip(solution.astype(int), potencias)):
    terminos.append(f"{gen}×{pot}")
    
formula = " + ".join(terminos)
print(f"   {formula} = {int(solution_fitness)}")
print()

# Verificar si es la solución óptima
if int(solution_fitness) == 63:
    print("✅ ¡SOLUCIÓN ÓPTIMA ENCONTRADA!")
    print("   El cromosoma [1, 1, 1, 1, 1, 1] representa el valor máximo: 63")
else:
    print(f"⚠️  Solución subóptima. El valor máximo posible es 63.")
    print(f"   Diferencia: {63 - int(solution_fitness)} puntos")
