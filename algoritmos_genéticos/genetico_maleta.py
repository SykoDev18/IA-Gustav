import pygad
import numpy as np
import matplotlib.pyplot as plt

# --- Definición de paquetes ---
pesos = np.array([4, 7, 3, 5, 6])      # pesos de los 5 paquetes
valores = np.array([10, 13, 6, 9, 12]) # valores de los 5 paquetes
capacidad = 15                         # capacidad máxima de la mochila

num_genes = len(pesos)

# Para guardar mejor fitness por generación
best_fitness_per_gen = []

# --- Función de fitness ---
def fitness_func(ga_instance, solution, solution_idx):
    total_peso = np.sum(solution * pesos)
    total_valor = np.sum(solution * valores)
    
    if total_peso > capacidad:
        return 0  # penalización si excede la capacidad
    return total_valor  # buscamos maximizar valor

# --- Callback por generación ---
def on_generation(ga_instance):
    best_fitness = np.max(ga_instance.last_generation_fitness)
    best_fitness_per_gen.append(best_fitness)
    print(f"Generación {ga_instance.generations_completed}: Mejor valor = {best_fitness}")

# --- Crear GA ---
ga_instance = pygad.GA(
    num_generations=50,
    num_parents_mating=2,
    fitness_func=fitness_func,
    sol_per_pop=10,
    num_genes=num_genes,
    gene_space=[0, 1],  # cada gen representa tomar (1) o no (0) el paquete
    mutation_type="random",
    mutation_probability=0.2,
    on_generation=on_generation
)

# --- Ejecutar GA ---
ga_instance.run()

# --- Mejor solución ---
solution, solution_fitness, _ = ga_instance.best_solution()
print("\n📌 Mejor solución encontrada:")
print("Selección de paquetes (0 = no, 1 = sí):", solution)
print("Valor total:", np.sum(solution * valores))
print("Peso total:", np.sum(solution * pesos), "kg")

# --- Gráfica de evolución del fitness ---
plt.figure(figsize=(8,4))
plt.plot(best_fitness_per_gen, marker="o")
plt.title("Evolución del mejor valor de la mochila")
plt.xlabel("Generación")
plt.ylabel("Mejor valor")
plt.grid(True)
plt.show()
