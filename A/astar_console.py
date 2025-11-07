"""
Implementación del Algoritmo A* en Consola
==========================================
Versión en consola pura sin dependencias gráficas.
Permite configurar el mundo mediante entradas de texto.

Símbolos:
- ' ' : Celda vacía
- '#' : Obstáculo
- 'I' : Inicio
- 'F' : Fin
- '*' : Camino encontrado
- 'o' : Nodos explorados
"""

import heapq
from typing import List, Tuple, Optional


class Node:
    """Representa una celda/nodo en la cuadrícula"""
    
    def __init__(self, row: int, col: int):
        self.row = row
        self.col = col
        self.g = float('inf')  # Costo desde el inicio
        self.h = 0             # Heurística estimada al final
        self.f = float('inf')  # g + h
        self.parent = None     # Nodo padre en el camino
        self.is_obstacle = False
        
    def reset(self):
        """Resetea el nodo para una nueva búsqueda"""
        self.g = float('inf')
        self.h = 0
        self.f = float('inf')
        self.parent = None
    
    def __lt__(self, other):
        """Comparador para el heap (prioridad por f)"""
        return self.f < other.f
    
    def __eq__(self, other):
        """Igualdad basada en posición"""
        return self.row == other.row and self.col == other.col
    
    def __hash__(self):
        """Hash para usar en sets"""
        return hash((self.row, self.col))
    
    def __repr__(self):
        return f"Node({self.row}, {self.col})"


class Grid:
    """Maneja la cuadrícula y los nodos"""
    
    # Costos de movimiento
    COST_STRAIGHT = 10  # Horizontal/Vertical
    COST_DIAGONAL = 14  # Diagonal
    
    def __init__(self, size: int):
        self.size = size
        self.nodes = [[Node(row, col) for col in range(size)] for row in range(size)]
        self.start = None
        self.end = None
        
    def get_node(self, row: int, col: int) -> Optional[Node]:
        """Obtiene un nodo de la cuadrícula"""
        if 0 <= row < self.size and 0 <= col < self.size:
            return self.nodes[row][col]
        return None
    
    def set_start(self, row: int, col: int) -> bool:
        """Define el nodo de inicio"""
        node = self.get_node(row, col)
        if node and not node.is_obstacle:
            self.start = node
            return True
        return False
    
    def set_end(self, row: int, col: int) -> bool:
        """Define el nodo final"""
        node = self.get_node(row, col)
        if node and not node.is_obstacle:
            self.end = node
            return True
        return False
    
    def set_obstacle(self, row: int, col: int) -> bool:
        """Marca una celda como obstáculo"""
        node = self.get_node(row, col)
        if node and node != self.start and node != self.end:
            node.is_obstacle = True
            return True
        return False
    
    def get_neighbors(self, node: Node) -> List[Tuple[Node, int]]:
        """
        Obtiene los vecinos válidos de un nodo con sus costos.
        Incluye movimientos diagonales con restricción de esquinas.
        
        Returns:
            Lista de tuplas (nodo_vecino, costo_movimiento)
        """
        neighbors = []
        row, col = node.row, node.col
        
        # Direcciones: (fila, columna, costo, es_diagonal)
        directions = [
            # Movimientos rectos
            (-1, 0, self.COST_STRAIGHT, False),  # Arriba
            (1, 0, self.COST_STRAIGHT, False),   # Abajo
            (0, -1, self.COST_STRAIGHT, False),  # Izquierda
            (0, 1, self.COST_STRAIGHT, False),   # Derecha
            # Movimientos diagonales
            (-1, -1, self.COST_DIAGONAL, True),  # Arriba-Izquierda
            (-1, 1, self.COST_DIAGONAL, True),   # Arriba-Derecha
            (1, -1, self.COST_DIAGONAL, True),   # Abajo-Izquierda
            (1, 1, self.COST_DIAGONAL, True),    # Abajo-Derecha
        ]
        
        for dr, dc, cost, is_diagonal in directions:
            new_row, new_col = row + dr, col + dc
            neighbor = self.get_node(new_row, new_col)
            
            if neighbor and not neighbor.is_obstacle:
                # Para movimientos diagonales, verificar que no se corte esquina
                if is_diagonal:
                    # Verificar las dos celdas adyacentes
                    side1 = self.get_node(row + dr, col)
                    side2 = self.get_node(row, col + dc)
                    
                    # Solo permitir diagonal si ambos lados están libres
                    if side1 and side2 and not side1.is_obstacle and not side2.is_obstacle:
                        neighbors.append((neighbor, cost))
                else:
                    neighbors.append((neighbor, cost))
        
        return neighbors
    
    def reset_search(self):
        """Resetea el estado de búsqueda de todos los nodos"""
        for row in self.nodes:
            for node in row:
                node.reset()


class AStar:
    """Implementación del algoritmo A*"""
    
    @staticmethod
    def manhattan_distance(node1: Node, node2: Node) -> int:
        """
        Calcula la distancia Manhattan entre dos nodos.
        Esta es la heurística admisible para A*.
        
        La distancia Manhattan es la suma de las diferencias absolutas
        de las coordenadas, multiplicada por el costo de movimiento recto.
        """
        dx = abs(node1.row - node2.row)
        dy = abs(node1.col - node2.col)
        return (dx + dy) * Grid.COST_STRAIGHT
    
    @staticmethod
    def reconstruct_path(end_node: Node) -> List[Node]:
        """
        Reconstruye el camino desde el inicio hasta el fin
        siguiendo los punteros parent.
        """
        path = []
        current = end_node
        while current:
            path.append(current)
            current = current.parent
        return path[::-1]  # Invertir para obtener inicio -> fin
    
    @staticmethod
    def search(grid: Grid, verbose: bool = False) -> Optional[List[Node]]:
        """
        Ejecuta el algoritmo A* en la cuadrícula.
        
        Args:
            grid: Grid con inicio y fin definidos
            verbose: Si True, muestra información detallada del proceso
            
        Returns:
            Lista de nodos que forman el camino, o None si no existe
        """
        if not grid.start or not grid.end:
            if verbose:
                print("Error: Debe definir nodo de inicio y fin")
            return None
        
        # Resetear estado de búsqueda
        grid.reset_search()
        
        # Inicializar listas
        open_set = []  # Min-heap por valor f
        open_set_hash = set()  # Para búsqueda rápida
        closed_set = set()  # Nodos ya explorados
        
        # Configurar nodo inicial
        start = grid.start
        start.g = 0
        start.h = AStar.manhattan_distance(start, grid.end)
        start.f = start.g + start.h
        
        heapq.heappush(open_set, start)
        open_set_hash.add(start)
        
        nodes_explored = 0
        
        if verbose:
            print("\n=== Iniciando búsqueda A* ===")
            print(f"Inicio: ({start.row}, {start.col})")
            print(f"Fin: ({grid.end.row}, {grid.end.col})")
            print(f"Heurística inicial: {start.h}\n")
        
        # Búsqueda A*
        while open_set:
            # Obtener nodo con menor f de la lista abierta
            current = heapq.heappop(open_set)
            open_set_hash.remove(current)
            closed_set.add(current)
            nodes_explored += 1
            
            if verbose and nodes_explored % 10 == 0:
                print(f"Explorando nodo {nodes_explored}: ({current.row}, {current.col}) - f={current.f:.1f}")
            
            # ¿Llegamos al destino?
            if current == grid.end:
                path = AStar.reconstruct_path(current)
                if verbose:
                    print(f"\n¡Camino encontrado!")
                    print(f"Nodos explorados: {nodes_explored}")
                    print(f"Longitud del camino: {len(path)}")
                    print(f"Costo total: {current.g}")
                return path
            
            # Explorar vecinos
            for neighbor, move_cost in grid.get_neighbors(current):
                if neighbor in closed_set:
                    continue
                
                # Calcular nuevo costo g
                tentative_g = current.g + move_cost
                
                # ¿Es un mejor camino al vecino?
                if tentative_g < neighbor.g:
                    # Actualizar el vecino
                    neighbor.parent = current
                    neighbor.g = tentative_g
                    neighbor.h = AStar.manhattan_distance(neighbor, grid.end)
                    neighbor.f = neighbor.g + neighbor.h
                    
                    # Añadir a lista abierta si no está
                    if neighbor not in open_set_hash:
                        heapq.heappush(open_set, neighbor)
                        open_set_hash.add(neighbor)
        
        # No se encontró camino
        if verbose:
            print(f"\nNo se encontró camino")
            print(f"Nodos explorados: {nodes_explored}")
        
        return None


class ConsoleVisualizer:
    """Maneja la visualización en consola"""
    
    def __init__(self):
        self.grid = None
        self.path = None
        self.explored = set()
    
    def setup_grid(self):
        """Configuración inicial del grid mediante entrada del usuario"""
        print("\n" + "="*60)
        print("  CONFIGURACIÓN DEL MUNDO A*")
        print("="*60)
        
        # Tamaño del grid
        while True:
            try:
                size = int(input("\nIngrese el tamaño de la cuadrícula (N para NxN) [10-50]: "))
                if 10 <= size <= 50:
                    break
                print("Por favor ingrese un valor entre 10 y 50")
            except ValueError:
                print("Entrada inválida. Ingrese un número.")
        
        self.grid = Grid(size)
        print(f"\n✓ Cuadrícula de {size}x{size} creada")
        
        # Punto de inicio
        print("\n--- Definir Punto de Inicio ---")
        while True:
            try:
                row = int(input(f"Fila del inicio [0-{size-1}]: "))
                col = int(input(f"Columna del inicio [0-{size-1}]: "))
                if self.grid.set_start(row, col):
                    print(f"✓ Inicio definido en ({row}, {col})")
                    break
                print("Posición inválida. Intente de nuevo.")
            except ValueError:
                print("Entrada inválida. Ingrese números.")
        
        # Punto final
        print("\n--- Definir Punto Final ---")
        while True:
            try:
                row = int(input(f"Fila del final [0-{size-1}]: "))
                col = int(input(f"Columna del final [0-{size-1}]: "))
                if self.grid.set_end(row, col):
                    print(f"✓ Final definido en ({row}, {col})")
                    break
                print("Posición inválida. Intente de nuevo.")
            except ValueError:
                print("Entrada inválida. Ingrese números.")
        
        # Obstáculos
        print("\n--- Definir Obstáculos ---")
        print("Ingrese las coordenadas de los obstáculos.")
        print("Formato: fila,columna (ejemplo: 5,3)")
        print("Escriba 'fin' cuando termine, o 'random' para generar aleatorios\n")
        
        while True:
            entrada = input("Obstáculo (o 'fin'/'random'): ").strip().lower()
            
            if entrada == 'fin':
                break
            elif entrada == 'random':
                self.add_random_obstacles()
                break
            
            try:
                parts = entrada.split(',')
                if len(parts) == 2:
                    row = int(parts[0].strip())
                    col = int(parts[1].strip())
                    if self.grid.set_obstacle(row, col):
                        print(f"  ✓ Obstáculo en ({row}, {col})")
                    else:
                        print(f"  ✗ No se pudo colocar obstáculo en ({row}, {col})")
            except ValueError:
                print("  ✗ Formato inválido. Use: fila,columna")
        
        print(f"\n✓ Configuración completada")
    
    def add_random_obstacles(self):
        """Añade obstáculos aleatorios"""
        import random
        density = 0.25
        size = self.grid.size
        num_obstacles = int(size * size * density)
        added = 0
        
        for _ in range(num_obstacles * 2):  # Intentos extra
            row = random.randint(0, size - 1)
            col = random.randint(0, size - 1)
            if self.grid.set_obstacle(row, col):
                added += 1
            if added >= num_obstacles:
                break
        
        print(f"✓ {added} obstáculos aleatorios añadidos")
    
    def print_grid(self, show_explored: bool = False):
        """
        Imprime la cuadrícula en consola.
        
        Args:
            show_explored: Si True, muestra los nodos explorados
        """
        if not self.grid:
            return
        
        print("\n" + "="*60)
        
        # Encabezado con números de columna
        print("    ", end="")
        for col in range(self.grid.size):
            print(f"{col%10}", end=" ")
        print("\n   +" + "-"*(self.grid.size*2) + "+")
        
        # Imprimir grid
        for row in range(self.grid.size):
            print(f"{row:2d} |", end=" ")
            
            for col in range(self.grid.size):
                node = self.grid.get_node(row, col)
                
                # Determinar símbolo
                if node == self.grid.start:
                    symbol = 'I'
                elif node == self.grid.end:
                    symbol = 'F'
                elif node.is_obstacle:
                    symbol = '#'
                elif self.path and node in self.path:
                    symbol = '*'
                elif show_explored and node in self.explored:
                    symbol = 'o'
                else:
                    symbol = ' '
                
                print(symbol, end=" ")
            
            print("|")
        
        print("   +" + "-"*(self.grid.size*2) + "+")
        print("\nLeyenda: I=Inicio F=Fin #=Obstáculo *=Camino o=Explorado")
        print("="*60 + "\n")
    
    def run(self):
        """Ejecuta la aplicación en consola"""
        print("\n" + "#"*60)
        print("#" + " "*58 + "#")
        print("#" + " "*15 + "A* PATHFINDING CONSOLE" + " "*22 + "#")
        print("#" + " "*58 + "#")
        print("#"*60)
        
        # Configurar grid
        self.setup_grid()
        
        # Mostrar grid inicial
        print("\n--- GRID INICIAL ---")
        self.print_grid()
        
        # Ejecutar A*
        input("Presione ENTER para ejecutar el algoritmo A*...")
        
        print("\nEjecutando A*...")
        verbose = input("¿Mostrar proceso detallado? (s/n): ").lower() == 's'
        
        self.path = AStar.search(self.grid, verbose=verbose)
        
        # Recolectar nodos explorados para visualización
        for row in self.grid.nodes:
            for node in row:
                if node.g != float('inf'):
                    self.explored.add(node)
        
        # Mostrar resultado
        print("\n" + "="*60)
        if self.path:
            print("  ✓ ¡CAMINO ENCONTRADO!")
            print("="*60)
            print(f"\nLongitud del camino: {len(self.path)} nodos")
            print(f"Costo total: {self.grid.end.g}")
            print(f"Nodos explorados: {len(self.explored)}")
            
            # Mostrar coordenadas del camino
            if input("\n¿Mostrar coordenadas del camino? (s/n): ").lower() == 's':
                print("\nCamino (fila, columna):")
                for i, node in enumerate(self.path):
                    print(f"  {i+1}. ({node.row}, {node.col})")
        else:
            print("  ✗ NO SE ENCONTRÓ CAMINO")
            print("="*60)
            print(f"\nNodos explorados: {len(self.explored)}")
            print("No existe un camino válido entre inicio y fin.")
        
        # Mostrar grid final
        print("\n--- GRID FINAL ---")
        show_exp = input("¿Mostrar nodos explorados? (s/n): ").lower() == 's'
        self.print_grid(show_explored=show_exp)
        
        # Opciones finales
        print("\nOpciones:")
        print("1. Intentar con nuevo mundo")
        print("2. Salir")
        
        choice = input("\nSeleccione opción [1-2]: ").strip()
        if choice == '1':
            self.path = None
            self.explored = set()
            self.run()


def main():
    """Función principal"""
    visualizer = ConsoleVisualizer()
    visualizer.run()
    print("\n¡Gracias por usar A* Pathfinding Console!\n")


if __name__ == "__main__":
    main()
