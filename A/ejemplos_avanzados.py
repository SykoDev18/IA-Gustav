"""
Ejemplos de Modificaciones Avanzadas para A*
=============================================
Este archivo contiene ejemplos de cómo modificar y extender
las implementaciones de A* para diferentes propósitos.
"""

# ==============================================================================
# EJEMPLO 1: Diferentes Heurísticas
# ==============================================================================

def heuristica_euclidiana(node1, node2):
    """
    Distancia Euclidiana (línea recta)
    Más optimista que Manhattan, puede explorar menos nodos
    """
    dx = node1.row - node2.row
    dy = node1.col - node2.col
    return int(((dx**2 + dy**2) ** 0.5) * 10)


def heuristica_chebyshev(node1, node2):
    """
    Distancia Chebyshev (movimiento de rey en ajedrez)
    Permite diagonales ilimitadas
    """
    dx = abs(node1.row - node2.row)
    dy = abs(node1.col - node2.col)
    return max(dx, dy) * 10


def heuristica_octile(node1, node2):
    """
    Distancia Octile (óptima para movimiento con diagonales)
    Más precisa que Manhattan cuando se permiten diagonales
    """
    dx = abs(node1.row - node2.row)
    dy = abs(node1.col - node2.col)
    return 10 * (dx + dy) + (14 - 2 * 10) * min(dx, dy)


def heuristica_personalizada(node1, node2, grid):
    """
    Heurística personalizada que considera obstáculos cercanos
    """
    base = abs(node1.row - node2.row) + abs(node1.col - node2.col)
    
    # Penalizar si hay muchos obstáculos cerca
    penalty = 0
    for dr in [-1, 0, 1]:
        for dc in [-1, 0, 1]:
            neighbor = grid.get_node(node1.row + dr, node1.col + dc)
            if neighbor and neighbor.is_obstacle:
                penalty += 5
    
    return base * 10 + penalty


# ==============================================================================
# EJEMPLO 2: Terreno con Diferentes Costos
# ==============================================================================

class TerrainNode:
    """Nodo extendido con tipo de terreno"""
    
    TERRAIN_COSTS = {
        'normal': 1.0,    # Terreno normal
        'grass': 1.2,     # Pasto (más lento)
        'water': 2.0,     # Agua (muy lento)
        'road': 0.5,      # Carretera (rápido)
        'mountain': 3.0,  # Montaña (muy lento)
    }
    
    def __init__(self, row, col, terrain='normal'):
        self.row = row
        self.col = col
        self.terrain = terrain
        self.g = float('inf')
        self.h = 0
        self.f = float('inf')
        self.parent = None
        self.is_obstacle = False
    
    def get_terrain_cost(self):
        """Obtiene el multiplicador de costo del terreno"""
        return self.TERRAIN_COSTS.get(self.terrain, 1.0)


def get_neighbors_with_terrain(node, grid):
    """
    Versión modificada que considera costos de terreno
    """
    neighbors = []
    base_costs = [(0, 1, 10), (1, 0, 10), (0, -1, 10), (-1, 0, 10),
                  (1, 1, 14), (1, -1, 14), (-1, 1, 14), (-1, -1, 14)]
    
    for dr, dc, base_cost in base_costs:
        new_row, new_col = node.row + dr, node.col + dc
        neighbor = grid.get_node(new_row, new_col)
        
        if neighbor and not neighbor.is_obstacle:
            # Aplicar multiplicador de terreno
            terrain_multiplier = neighbor.get_terrain_cost()
            actual_cost = int(base_cost * terrain_multiplier)
            neighbors.append((neighbor, actual_cost))
    
    return neighbors


# ==============================================================================
# EJEMPLO 3: Múltiples Agentes
# ==============================================================================

class MultiAgentAStar:
    """Maneja múltiples agentes con A*"""
    
    def __init__(self, grid):
        self.grid = grid
        self.agents = []
    
    def add_agent(self, start, goal, agent_id):
        """Añade un agente con inicio y meta"""
        self.agents.append({
            'id': agent_id,
            'start': start,
            'goal': goal,
            'path': None
        })
    
    def find_all_paths(self):
        """Encuentra caminos para todos los agentes"""
        from astar_console import AStar
        
        for agent in self.agents:
            self.grid.start = agent['start']
            self.grid.end = agent['goal']
            agent['path'] = AStar.search(self.grid)
            self.grid.reset_search()
    
    def detect_collisions(self):
        """Detecta colisiones entre caminos de agentes"""
        collisions = []
        
        for i, agent1 in enumerate(self.agents):
            for j, agent2 in enumerate(self.agents[i+1:], i+1):
                if agent1['path'] and agent2['path']:
                    # Verificar intersecciones
                    path1_set = set(agent1['path'])
                    path2_set = set(agent2['path'])
                    intersections = path1_set & path2_set
                    
                    if intersections:
                        collisions.append({
                            'agents': (agent1['id'], agent2['id']),
                            'points': list(intersections)
                        })
        
        return collisions


# ==============================================================================
# EJEMPLO 4: Variantes del Algoritmo
# ==============================================================================

def dijkstra_search(grid):
    """
    Algoritmo de Dijkstra (A* con h(n) = 0)
    Garantiza el camino más corto sin heurística
    """
    import heapq
    
    if not grid.start or not grid.end:
        return None
    
    grid.reset_search()
    
    start = grid.start
    start.g = 0
    start.h = 0  # Sin heurística
    start.f = 0
    
    open_set = [start]
    open_hash = {start}
    
    while open_set:
        current = heapq.heappop(open_set)
        open_hash.remove(current)
        
        if current == grid.end:
            return reconstruct_path(current)
        
        for neighbor, cost in grid.get_neighbors(current):
            if neighbor.g > current.g + cost:
                neighbor.g = current.g + cost
                neighbor.f = neighbor.g  # f = g (sin h)
                neighbor.parent = current
                
                if neighbor not in open_hash:
                    heapq.heappush(open_set, neighbor)
                    open_hash.add(neighbor)
    
    return None


def greedy_best_first(grid):
    """
    Búsqueda Greedy Best-First (solo usa heurística)
    Más rápido pero no garantiza óptimo
    """
    import heapq
    
    if not grid.start or not grid.end:
        return None
    
    grid.reset_search()
    
    start = grid.start
    start.h = manhattan_distance(start, grid.end)
    start.f = start.h  # Solo heurística
    
    open_set = [start]
    closed = set()
    
    while open_set:
        current = heapq.heappop(open_set)
        
        if current in closed:
            continue
        
        closed.add(current)
        
        if current == grid.end:
            return reconstruct_path(current)
        
        for neighbor, cost in grid.get_neighbors(current):
            if neighbor not in closed:
                neighbor.h = manhattan_distance(neighbor, grid.end)
                neighbor.f = neighbor.h
                neighbor.parent = current
                heapq.heappush(open_set, neighbor)
    
    return None


def bidirectional_astar(grid):
    """
    A* bidireccional (busca desde inicio y fin simultáneamente)
    Puede ser más eficiente en espacios grandes
    """
    import heapq
    
    if not grid.start or not grid.end:
        return None
    
    # Inicializar dos búsquedas
    forward_open = [grid.start]
    backward_open = [grid.end]
    
    forward_closed = set()
    backward_closed = set()
    
    grid.start.g = 0
    grid.end.g = 0
    
    # Buscar hasta que se encuentren
    while forward_open and backward_open:
        # Expandir desde el inicio
        if forward_open:
            current_f = heapq.heappop(forward_open)
            forward_closed.add(current_f)
            
            # ¿Se encontró con la búsqueda inversa?
            if current_f in backward_closed:
                return merge_paths(current_f)
            
            for neighbor, cost in grid.get_neighbors(current_f):
                if neighbor not in forward_closed:
                    # Actualizar y añadir
                    tentative_g = current_f.g + cost
                    if tentative_g < neighbor.g:
                        neighbor.g = tentative_g
                        neighbor.parent = current_f
                        heapq.heappush(forward_open, neighbor)
        
        # Expandir desde el final (similar)
        # ... implementación similar para backward
    
    return None


# ==============================================================================
# EJEMPLO 5: Visualización Personalizada
# ==============================================================================

class EnhancedVisualizer:
    """Visualizador con características adicionales"""
    
    def __init__(self, grid):
        self.grid = grid
        self.history = []  # Historial de estados
        self.statistics = {
            'nodes_expanded': 0,
            'nodes_generated': 0,
            'max_frontier': 0,
            'time_elapsed': 0
        }
    
    def track_state(self, open_set, closed_set):
        """Guarda el estado actual para replay"""
        self.history.append({
            'open': list(open_set),
            'closed': list(closed_set)
        })
    
    def calculate_heatmap(self):
        """Genera mapa de calor de nodos visitados"""
        heatmap = [[0 for _ in range(self.grid.size)] 
                   for _ in range(self.grid.size)]
        
        for state in self.history:
            for node in state['closed']:
                heatmap[node.row][node.col] += 1
        
        return heatmap
    
    def replay_animation(self, speed=100):
        """Reproduce la búsqueda paso a paso"""
        for i, state in enumerate(self.history):
            print(f"\n--- Paso {i+1}/{len(self.history)} ---")
            print(f"Nodos abiertos: {len(state['open'])}")
            print(f"Nodos cerrados: {len(state['closed'])}")
            # Dibujar estado
            # ... código de visualización


# ==============================================================================
# EJEMPLO 6: Optimizaciones de Rendimiento
# ==============================================================================

class OptimizedAStar:
    """Versión optimizada de A* para grids grandes"""
    
    @staticmethod
    def search_with_jump_points(grid):
        """
        Jump Point Search (JPS)
        Optimización de A* que reduce nodos explorados
        """
        # Identificar "jump points" (puntos clave en el grid)
        # Saltar directamente entre estos puntos
        # Reduce drásticamente el número de nodos explorados
        pass
    
    @staticmethod
    def search_with_pruning(grid):
        """
        A* con poda de simetría
        Elimina caminos simétricos redundantes
        """
        pass
    
    @staticmethod
    def search_with_caching(grid):
        """
        A* con caché de heurísticas
        Guarda heurísticas calculadas previamente
        """
        heuristic_cache = {}
        
        def cached_heuristic(node1, node2):
            key = (node1.row, node1.col, node2.row, node2.col)
            if key not in heuristic_cache:
                heuristic_cache[key] = manhattan_distance(node1, node2)
            return heuristic_cache[key]
        
        # Usar cached_heuristic en lugar de manhattan_distance
        pass


# ==============================================================================
# EJEMPLO 7: Análisis y Comparación
# ==============================================================================

class AlgorithmComparator:
    """Compara diferentes algoritmos de pathfinding"""
    
    def __init__(self, grid):
        self.grid = grid
        self.results = {}
    
    def run_all_algorithms(self):
        """Ejecuta y compara múltiples algoritmos"""
        import time
        
        algorithms = {
            'A*': self.run_astar,
            'Dijkstra': self.run_dijkstra,
            'Greedy': self.run_greedy,
            'BFS': self.run_bfs
        }
        
        for name, algorithm in algorithms.items():
            start_time = time.time()
            path = algorithm()
            elapsed = time.time() - start_time
            
            self.results[name] = {
                'path': path,
                'time': elapsed,
                'length': len(path) if path else 0,
                'cost': path[-1].g if path else float('inf')
            }
    
    def print_comparison(self):
        """Imprime tabla comparativa"""
        print("\n" + "="*70)
        print(f"{'Algoritmo':<15} {'Tiempo (s)':<15} {'Longitud':<15} {'Costo':<15}")
        print("="*70)
        
        for name, result in self.results.items():
            print(f"{name:<15} {result['time']:<15.4f} "
                  f"{result['length']:<15} {result['cost']:<15.1f}")
        
        print("="*70)


# ==============================================================================
# EJEMPLO 8: Integración con Otras Aplicaciones
# ==============================================================================

class AStarAPI:
    """API para integrar A* en otras aplicaciones"""
    
    @staticmethod
    def find_path_json(grid_data, start, end, obstacles):
        """
        Entrada/salida en formato JSON
        
        Args:
            grid_data: {"size": 10}
            start: [0, 0]
            end: [9, 9]
            obstacles: [[2, 3], [4, 5], ...]
        
        Returns:
            {
                "success": true,
                "path": [[0,0], [1,1], ...],
                "cost": 126,
                "nodes_explored": 45
            }
        """
        from astar_console import Grid, AStar
        
        # Crear grid
        grid = Grid(grid_data['size'])
        grid.set_start(start[0], start[1])
        grid.set_end(end[0], end[1])
        
        # Añadir obstáculos
        for obs in obstacles:
            grid.set_obstacle(obs[0], obs[1])
        
        # Buscar
        path = AStar.search(grid)
        
        # Formatear resultado
        if path:
            return {
                "success": True,
                "path": [[n.row, n.col] for n in path],
                "cost": grid.end.g,
                "nodes_explored": sum(1 for row in grid.nodes 
                                     for n in row if n.g != float('inf'))
            }
        else:
            return {
                "success": False,
                "error": "No path found"
            }


# ==============================================================================
# FUNCIONES AUXILIARES
# ==============================================================================

def manhattan_distance(node1, node2):
    """Distancia Manhattan estándar"""
    return (abs(node1.row - node2.row) + abs(node1.col - node2.col)) * 10


def reconstruct_path(end_node):
    """Reconstruye el camino desde el final"""
    path = []
    current = end_node
    while current:
        path.append(current)
        current = current.parent
    return path[::-1]


# ==============================================================================
# EJEMPLO DE USO
# ==============================================================================

if __name__ == "__main__":
    print("="*70)
    print("  EJEMPLOS DE MODIFICACIONES AVANZADAS PARA A*")
    print("="*70)
    print("\nEste archivo contiene ejemplos de código para:")
    print("  1. Diferentes heurísticas")
    print("  2. Terreno con costos variables")
    print("  3. Múltiples agentes")
    print("  4. Variantes del algoritmo")
    print("  5. Visualización personalizada")
    print("  6. Optimizaciones de rendimiento")
    print("  7. Análisis y comparación")
    print("  8. Integración con otras aplicaciones")
    print("\nPara usar estos ejemplos:")
    print("  - Copia el código relevante a tus archivos astar_*.py")
    print("  - Adapta según tus necesidades")
    print("  - Consulta los comentarios para entender cada modificación")
    print("\n" + "="*70)
