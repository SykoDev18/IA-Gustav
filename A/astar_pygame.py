"""
Implementación del Algoritmo A* con Pygame
==========================================
Versión con interfaz gráfica interactiva que permite visualizar
el proceso de búsqueda del camino óptimo.

Controles:
- Click Izquierdo: Primer click = Inicio, Segundo click = Fin, Resto = Obstáculos
- Click Derecho: Borrar celdas
- ESPACIO: Ejecutar algoritmo A*
- C: Limpiar cuadrícula
- R: Reiniciar con obstáculos aleatorios
"""

import pygame
import heapq
from enum import Enum
import random

# Configuración del Grid
GRID_SIZE = 30  # NxN celdas (configurable)
CELL_SIZE = 20  # Tamaño de cada celda en píxeles
MARGIN = 1      # Espacio entre celdas
WINDOW_WIDTH = GRID_SIZE * (CELL_SIZE + MARGIN) + MARGIN
WINDOW_HEIGHT = WINDOW_WIDTH + 100  # Espacio extra para instrucciones

# Definición de Colores
class Color(Enum):
    WHITE = (255, 255, 255)      # Celda vacía
    BLACK = (50, 50, 50)         # Obstáculo
    GREEN = (0, 255, 0)          # Inicio
    RED = (255, 0, 0)            # Fin
    CYAN = (0, 255, 255)         # Lista abierta
    LIGHT_BLUE = (135, 206, 250) # Lista cerrada
    YELLOW = (255, 255, 0)       # Camino final
    GRAY = (200, 200, 200)       # Grid
    DARK_GRAY = (100, 100, 100)  # Fondo

# Costos de Movimiento
COST_STRAIGHT = 10  # Horizontal/Vertical
COST_DIAGONAL = 14  # Diagonal


class Node:
    """Representa una celda/nodo en la cuadrícula"""
    
    def __init__(self, row, col):
        self.row = row
        self.col = col
        self.g = float('inf')  # Costo desde el inicio
        self.h = 0             # Heurística estimada al final
        self.f = float('inf')  # g + h
        self.parent = None     # Nodo padre en el camino
        self.is_obstacle = False
        self.is_start = False
        self.is_end = False
        self.in_open = False
        self.in_closed = False
        
    def reset(self):
        """Resetea el nodo para una nueva búsqueda"""
        self.g = float('inf')
        self.h = 0
        self.f = float('inf')
        self.parent = None
        self.in_open = False
        self.in_closed = False
    
    def __lt__(self, other):
        """Comparador para el heap (prioridad por f)"""
        return self.f < other.f
    
    def __eq__(self, other):
        """Igualdad basada en posición"""
        return self.row == other.row and self.col == other.col
    
    def __hash__(self):
        """Hash para usar en sets"""
        return hash((self.row, self.col))


class Grid:
    """Maneja la cuadrícula y los nodos"""
    
    def __init__(self, size):
        self.size = size
        self.nodes = [[Node(row, col) for col in range(size)] for row in range(size)]
        self.start = None
        self.end = None
        
    def get_node(self, row, col):
        """Obtiene un nodo de la cuadrícula"""
        if 0 <= row < self.size and 0 <= col < self.size:
            return self.nodes[row][col]
        return None
    
    def get_neighbors(self, node):
        """
        Obtiene los vecinos válidos de un nodo.
        Incluye movimientos diagonales con restricción de esquinas.
        """
        neighbors = []
        row, col = node.row, node.col
        
        # Direcciones: (fila, columna, costo, es_diagonal)
        directions = [
            # Movimientos rectos
            (-1, 0, COST_STRAIGHT, False),  # Arriba
            (1, 0, COST_STRAIGHT, False),   # Abajo
            (0, -1, COST_STRAIGHT, False),  # Izquierda
            (0, 1, COST_STRAIGHT, False),   # Derecha
            # Movimientos diagonales
            (-1, -1, COST_DIAGONAL, True),  # Arriba-Izquierda
            (-1, 1, COST_DIAGONAL, True),   # Arriba-Derecha
            (1, -1, COST_DIAGONAL, True),   # Abajo-Izquierda
            (1, 1, COST_DIAGONAL, True),    # Abajo-Derecha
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
    
    def clear(self):
        """Limpia toda la cuadrícula"""
        for row in self.nodes:
            for node in row:
                node.is_obstacle = False
                node.is_start = False
                node.is_end = False
                node.reset()
        self.start = None
        self.end = None
    
    def add_random_obstacles(self, density=0.3):
        """Añade obstáculos aleatorios a la cuadrícula"""
        self.clear()
        num_obstacles = int(self.size * self.size * density)
        
        for _ in range(num_obstacles):
            row = random.randint(0, self.size - 1)
            col = random.randint(0, self.size - 1)
            node = self.get_node(row, col)
            if node and not node.is_start and not node.is_end:
                node.is_obstacle = True


class AStar:
    """Implementación del algoritmo A*"""
    
    @staticmethod
    def manhattan_distance(node1, node2):
        """
        Calcula la distancia Manhattan entre dos nodos.
        Heurística admisible para A*.
        """
        return abs(node1.row - node2.row) + abs(node1.col - node2.col)
    
    @staticmethod
    def reconstruct_path(end_node):
        """Reconstruye el camino desde el inicio hasta el fin"""
        path = []
        current = end_node
        while current:
            path.append(current)
            current = current.parent
        return path[::-1]  # Invertir para obtener inicio -> fin
    
    @staticmethod
    def search(grid, visualize_callback=None):
        """
        Ejecuta el algoritmo A* en la cuadrícula.
        
        Args:
            grid: Grid con inicio y fin definidos
            visualize_callback: Función para visualizar el proceso
            
        Returns:
            Lista de nodos que forman el camino, o None si no existe
        """
        if not grid.start or not grid.end:
            return None
        
        # Resetear estado de búsqueda
        grid.reset_search()
        
        # Inicializar listas
        open_set = []
        open_set_hash = set()
        
        # Configurar nodo inicial
        start = grid.start
        start.g = 0
        start.h = AStar.manhattan_distance(start, grid.end)
        start.f = start.g + start.h
        
        heapq.heappush(open_set, start)
        open_set_hash.add(start)
        start.in_open = True
        
        # Búsqueda A*
        while open_set:
            # Obtener nodo con menor f
            current = heapq.heappop(open_set)
            open_set_hash.remove(current)
            current.in_open = False
            current.in_closed = True
            
            # Visualizar proceso
            if visualize_callback:
                visualize_callback()
            
            # ¿Llegamos al final?
            if current == grid.end:
                return AStar.reconstruct_path(current)
            
            # Explorar vecinos
            for neighbor, move_cost in grid.get_neighbors(current):
                if neighbor.in_closed:
                    continue
                
                # Calcular nuevo costo g
                tentative_g = current.g + move_cost
                
                # ¿Es mejor camino?
                if tentative_g < neighbor.g:
                    neighbor.parent = current
                    neighbor.g = tentative_g
                    neighbor.h = AStar.manhattan_distance(neighbor, grid.end) * COST_STRAIGHT
                    neighbor.f = neighbor.g + neighbor.h
                    
                    if neighbor not in open_set_hash:
                        heapq.heappush(open_set, neighbor)
                        open_set_hash.add(neighbor)
                        neighbor.in_open = True
        
        return None  # No se encontró camino


class AStarVisualizer:
    """Maneja la visualización con Pygame"""
    
    def __init__(self, grid_size):
        pygame.init()
        self.grid = Grid(grid_size)
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption("A* Pathfinding Visualizer")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.Font(None, 24)
        
        self.path = None
        self.mode = "setup"  # setup, running, finished
        self.first_click = True  # Para definir inicio primero
        
    def get_cell_from_pos(self, pos):
        """Convierte posición del mouse a coordenadas de celda"""
        x, y = pos
        if y > WINDOW_WIDTH:  # Fuera del grid
            return None, None
        
        col = x // (CELL_SIZE + MARGIN)
        row = y // (CELL_SIZE + MARGIN)
        
        if 0 <= row < self.grid.size and 0 <= col < self.grid.size:
            return row, col
        return None, None
    
    def draw_cell(self, node):
        """Dibuja una celda en la pantalla"""
        x = node.col * (CELL_SIZE + MARGIN) + MARGIN
        y = node.row * (CELL_SIZE + MARGIN) + MARGIN
        
        # Determinar color
        if node.is_start:
            color = Color.GREEN.value
        elif node.is_end:
            color = Color.RED.value
        elif node.is_obstacle:
            color = Color.BLACK.value
        elif self.path and node in self.path:
            color = Color.YELLOW.value
        elif node.in_closed:
            color = Color.LIGHT_BLUE.value
        elif node.in_open:
            color = Color.CYAN.value
        else:
            color = Color.WHITE.value
        
        pygame.draw.rect(self.screen, color, (x, y, CELL_SIZE, CELL_SIZE))
    
    def draw_grid(self):
        """Dibuja toda la cuadrícula"""
        self.screen.fill(Color.DARK_GRAY.value)
        
        # Dibujar celdas
        for row in self.grid.nodes:
            for node in row:
                self.draw_cell(node)
        
        # Dibujar instrucciones
        self.draw_instructions()
        
        pygame.display.flip()
    
    def draw_instructions(self):
        """Dibuja las instrucciones en la parte inferior"""
        y_offset = WINDOW_WIDTH + 10
        
        instructions = [
            "Click Izq: Inicio -> Fin -> Obstáculos | Click Der: Borrar",
            "ESPACIO: Ejecutar A* | C: Limpiar | R: Obstáculos Aleatorios"
        ]
        
        if self.mode == "finished" and self.path:
            info = f"Camino encontrado: {len(self.path)} pasos | Costo: {self.grid.end.g}"
            instructions.append(info)
        elif self.mode == "finished" and not self.path:
            instructions.append("No se encontró camino")
        
        for i, text in enumerate(instructions):
            surface = self.font.render(text, True, Color.WHITE.value)
            self.screen.blit(surface, (10, y_offset + i * 30))
    
    def handle_mouse_click(self, pos, button):
        """Maneja clicks del mouse"""
        row, col = self.get_cell_from_pos(pos)
        if row is None:
            return
        
        node = self.grid.get_node(row, col)
        
        if button == 1:  # Click izquierdo
            if not self.grid.start:  # Primer click: definir inicio
                node.is_start = True
                self.grid.start = node
            elif not self.grid.end:  # Segundo click: definir fin
                if node != self.grid.start:
                    node.is_end = True
                    self.grid.end = node
            else:  # Clicks posteriores: agregar obstáculos
                if not node.is_start and not node.is_end:
                    node.is_obstacle = True
        
        elif button == 3:  # Click derecho: borrar
            if node.is_start:
                node.is_start = False
                self.grid.start = None
            elif node.is_end:
                node.is_end = False
                self.grid.end = None
            else:
                node.is_obstacle = False
    
    def execute_astar(self):
        """Ejecuta el algoritmo A*"""
        if not self.grid.start or not self.grid.end:
            print("Debe definir inicio y fin primero")
            return
        
        self.mode = "running"
        self.path = None
        
        # Ejecutar A* con visualización
        def visualize():
            self.draw_grid()
            pygame.time.delay(10)  # Pequeña pausa para ver la animación
        
        self.path = AStar.search(self.grid, visualize_callback=visualize)
        self.mode = "finished"
        self.draw_grid()
    
    def run(self):
        """Loop principal de la aplicación"""
        running = True
        mouse_pressed = False
        
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    mouse_pressed = True
                    self.handle_mouse_click(event.pos, event.button)
                
                elif event.type == pygame.MOUSEBUTTONUP:
                    mouse_pressed = False
                
                elif event.type == pygame.MOUSEMOTION and mouse_pressed:
                    # Dibujar obstáculos arrastrando
                    if pygame.mouse.get_pressed()[0]:  # Click izquierdo
                        row, col = self.get_cell_from_pos(event.pos)
                        if row is not None and self.grid.start and self.grid.end:
                            node = self.grid.get_node(row, col)
                            if not node.is_start and not node.is_end:
                                node.is_obstacle = True
                
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE:
                        # Ejecutar A*
                        self.execute_astar()
                    
                    elif event.key == pygame.K_c:
                        # Limpiar cuadrícula
                        self.grid.clear()
                        self.path = None
                        self.mode = "setup"
                    
                    elif event.key == pygame.K_r:
                        # Generar obstáculos aleatorios
                        self.grid.add_random_obstacles()
                        self.path = None
                        self.mode = "setup"
            
            self.draw_grid()
            self.clock.tick(60)
        
        pygame.quit()


def main():
    """Función principal"""
    print("=== A* Pathfinding con Pygame ===")
    print("\nControles:")
    print("- Click Izquierdo: Definir Inicio -> Fin -> Obstáculos")
    print("- Click Derecho: Borrar celdas")
    print("- ESPACIO: Ejecutar algoritmo A*")
    print("- C: Limpiar cuadrícula")
    print("- R: Generar obstáculos aleatorios")
    print("\nIniciando visualizador...\n")
    
    visualizer = AStarVisualizer(GRID_SIZE)
    visualizer.run()


if __name__ == "__main__":
    main()
