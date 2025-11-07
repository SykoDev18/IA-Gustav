"""
Script de prueba rápida para A* en consola
Ejecuta un ejemplo predefinido sin interacción del usuario
"""

import sys
sys.path.append('.')

from astar_console import Grid, AStar, Node

# Crear un grid pequeño de prueba
print("="*60)
print("  PRUEBA RÁPIDA DE A*")
print("="*60)

# Configurar grid de 10x10
grid = Grid(10)

# Definir inicio y fin
grid.set_start(0, 0)
grid.set_end(9, 9)

# Añadir algunos obstáculos
obstacles = [
    (2, 2), (2, 3), (2, 4),
    (4, 6), (5, 6), (6, 6),
    (7, 2), (7, 3), (7, 4)
]

for row, col in obstacles:
    grid.set_obstacle(row, col)

# Imprimir grid inicial
print("\n--- GRID INICIAL ---")
print("\n    ", end="")
for col in range(grid.size):
    print(f"{col}", end=" ")
print("\n   +" + "-"*(grid.size*2) + "+")

for row in range(grid.size):
    print(f"{row:2d} |", end=" ")
    for col in range(grid.size):
        node = grid.get_node(row, col)
        if node == grid.start:
            symbol = 'I'
        elif node == grid.end:
            symbol = 'F'
        elif node.is_obstacle:
            symbol = '#'
        else:
            symbol = ' '
        print(symbol, end=" ")
    print("|")

print("   +" + "-"*(grid.size*2) + "+")

# Ejecutar A*
print("\n✓ Ejecutando A*...")
path = AStar.search(grid, verbose=True)

# Mostrar resultado
if path:
    print("\n--- GRID CON CAMINO ---")
    print("\n    ", end="")
    for col in range(grid.size):
        print(f"{col}", end=" ")
    print("\n   +" + "-"*(grid.size*2) + "+")
    
    for row in range(grid.size):
        print(f"{row:2d} |", end=" ")
        for col in range(grid.size):
            node = grid.get_node(row, col)
            if node == grid.start:
                symbol = 'I'
            elif node == grid.end:
                symbol = 'F'
            elif node.is_obstacle:
                symbol = '#'
            elif node in path:
                symbol = '*'
            else:
                symbol = ' '
            print(symbol, end=" ")
        print("|")
    
    print("   +" + "-"*(grid.size*2) + "+")
    print("\nLeyenda: I=Inicio F=Fin #=Obstáculo *=Camino")
    print(f"\n✓ Camino encontrado: {len(path)} pasos")
    print(f"✓ Costo total: {grid.end.g}")
else:
    print("\n✗ No se encontró camino")

print("\n" + "="*60)
