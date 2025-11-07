'''
    Ejemplo salida: 

        Posiciones de reinas (columna -> fila): [6. 2. 4. 6. 0. 3. 1. 7.]

        El tablero es de 8 columnas (0–7).

        Cada número indica en qué fila está la reina de esa columna.

        Columna 0 → Fila 6

        Columna 1 → Fila 2

        Columna 2 → Fila 4

        Columna 3 → Fila 6 (¡conflicto!, porque ya hay una en fila 6, col. 0)

        Columna 4 → Fila 0

        Columna 5 → Fila 3

        Columna 6 → Fila 1

        Columna 7 → Fila 7
         
         0 1 2 3 4 5 6 7
    0    . . . . ♛ . . .
    1    . . . . . . ♛ .
    2    . ♛ . . . . . .
    3    . . . . . ♛ . .
    4    . . ♛ . . . . .
    5    . . . . . . . .
    6    ♛ . . ♛ . . . .
    7    . . . . . . . ♛

'''

import pygad
import numpy as np

# --- Parámetro N ---
N = 8  # número de reinas (puedes cambiarlo a 4, 8, 10...)

# --- Función de fitness ---
def fitness_func(ga_instance, solution, solution_idx):
    # solution = arreglo con N valores (filas donde van las reinas)
    conflicts = 0
    
    # Comparamos todas las parejas de reinas
    for i in range(N):
        for j in range(i+1, N):
            # Si están en la misma fila
            if solution[i] == solution[j]:
                conflicts += 1
            # Si están en la misma diagonal
            if abs(solution[i] - solution[j]) == abs(i - j):
                conflicts += 1
    
    # Fitness = máximo posible - conflictos
    max_conflicts = (N*(N-1))//2  # total de pares posibles
    fitness = max_conflicts - conflicts
    return fitness

# --- Callback para imprimir progreso ---
def on_generation(ga_instance):
    best_sol, best_fit, _ = ga_instance.best_solution()
    print(f"Generación {ga_instance.generations_completed}: Mejor fitness = {best_fit}")

# --- Crear GA ---
ga_instance = pygad.GA(
    num_generations=500,
    num_parents_mating=4,
    fitness_func=fitness_func,
    sol_per_pop=20,
    num_genes=N,
    gene_space=list(range(N)),  # cada reina solo puede estar en una fila válida
    mutation_type="random",
    mutation_probability=0.2,
    on_generation=on_generation
)

# --- Ejecutar GA ---
ga_instance.run()

# --- Mejor solución ---
solution, solution_fitness, _ = ga_instance.best_solution()
print("\n📌 Mejor solución encontrada:")
print("Posiciones de reinas (columna -> fila):", solution)
print("Fitness alcanzado:", solution_fitness)

# --- Visualización de la solución ---
board = np.full((N, N), ".", dtype=str)
for col, row in enumerate(solution.astype(int)):  # convertir a int
    board[row, col] = "♛"

print("\nTablero de ajedrez:")
for row in board:
    print(" ".join(row))
