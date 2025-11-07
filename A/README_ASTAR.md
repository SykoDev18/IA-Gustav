# 🎯 Implementaciones del Algoritmo A* (A-Star)

Este proyecto contiene dos implementaciones completas del algoritmo de pathfinding A* en Python.

## 📁 Archivos del Proyecto

- **`astar_pygame.py`** - Versión con interfaz gráfica usando Pygame
- **`astar_console.py`** - Versión en consola pura (sin dependencias gráficas)
- **`README_ASTAR.md`** - Este archivo

## 🎮 Versión 1: A* con Pygame (Interfaz Gráfica)

### Características

✅ **Visualización interactiva** del algoritmo en tiempo real  
✅ **Cuadrícula configurable** de NxN celdas  
✅ **Animación del proceso** de búsqueda  
✅ **Colores diferenciados** para cada tipo de celda  
✅ **Control completo** mediante mouse y teclado  

### Requisitos

```bash
pip install pygame
```

### Uso

```bash
python astar_pygame.py
```

### Controles

| Control | Acción |
|---------|--------|
| **Click Izquierdo (1º)** | Definir punto de inicio (verde) |
| **Click Izquierdo (2º)** | Definir punto final (rojo) |
| **Click Izquierdo (resto)** | Dibujar obstáculos (negro) |
| **Click Izquierdo + Arrastrar** | Dibujar múltiples obstáculos |
| **Click Derecho** | Borrar celdas |
| **ESPACIO** | Ejecutar algoritmo A* |
| **C** | Limpiar toda la cuadrícula |
| **R** | Generar obstáculos aleatorios |

### Código de Colores

- 🟩 **Verde** - Punto de inicio
- 🟥 **Rojo** - Punto final
- ⬜ **Blanco** - Celda vacía
- ⬛ **Negro** - Obstáculo
- 🟦 **Celeste** - Nodos en lista abierta (por explorar)
- 🔵 **Azul claro** - Nodos en lista cerrada (explorados)
- 🟨 **Amarillo** - Camino final encontrado

### Capturas de Ejemplo

El programa mostrará:
1. El proceso de exploración en tiempo real
2. Estadísticas al finalizar (longitud del camino y costo)
3. Animación fluida del algoritmo

---

## 💻 Versión 2: A* en Consola (Python Puro)

### Características

✅ **Sin dependencias gráficas** - Solo Python estándar  
✅ **Configuración mediante texto**  
✅ **Visualización en ASCII**  
✅ **Información detallada** del proceso  
✅ **Modo verbose** opcional  

### Requisitos

```bash
# No requiere instalaciones adicionales
# Solo Python 3.6 o superior
```

### Uso

```bash
python astar_console.py
```

### Flujo de Uso

1. **Configurar tamaño** de la cuadrícula (10-50)
2. **Definir inicio** (coordenadas: fila, columna)
3. **Definir final** (coordenadas: fila, columna)
4. **Añadir obstáculos**:
   - Manualmente: formato `fila,columna` (ej: `5,3`)
   - Automáticamente: escribir `random`
   - Terminar: escribir `fin`
5. **Visualizar grid** inicial
6. **Ejecutar A*** (con o sin modo verbose)
7. **Ver resultado** con camino marcado

### Símbolos del Grid

```
I  = Inicio (Start)
F  = Fin (Goal)
#  = Obstáculo (Wall)
*  = Camino encontrado (Path)
o  = Nodos explorados (Explored)
   = Celda vacía (Empty)
```

### Ejemplo de Salida

```
    0 1 2 3 4 5 6 7 8 9
   +--------------------+
 0 | I     #            |
 1 |   o o # o o        |
 2 |   * * # * o        |
 3 |     * * * o        |
 4 |       * * o        |
 5 |         F          |
   +--------------------+

Longitud del camino: 12 nodos
Costo total: 110
Nodos explorados: 25
```

---

## 🧮 Detalles del Algoritmo A*

### Heurística: Distancia Manhattan

```python
h(n) = |x₁ - x₂| + |y₁ - y₂|
```

La distancia Manhattan es la suma de las diferencias absolutas en coordenadas, ideal para grids con movimiento ortogonal.

### Costos de Movimiento

- **Movimiento Recto** (↑ ↓ ← →): **10 unidades**
- **Movimiento Diagonal** (↖ ↗ ↙ ↘): **14 unidades** (aproximación de √2 × 10)

### Función de Evaluación

```
f(n) = g(n) + h(n)
```

Donde:
- **g(n)** = Costo real desde el inicio hasta n
- **h(n)** = Estimación heurística de n hasta el final
- **f(n)** = Costo total estimado del camino

### Restricción de Movimiento Diagonal

❌ **NO permitido** - Cortar esquinas de obstáculos:

```
. . #
. ? #    ← No se puede mover diagonalmente aquí
```

✅ **SÍ permitido** - Diagonal libre:

```
. . .
. ? .    ← Se puede mover diagonalmente
```

Esta implementación verifica ambas celdas adyacentes antes de permitir movimiento diagonal.

---

## 🏗️ Arquitectura del Código

Ambas versiones comparten una estructura modular:

### Clase `Node`
Representa cada celda del grid:
- **Atributos**: posición (row, col), costos (g, h, f), padre
- **Métodos**: comparación para heap, reset para nueva búsqueda

### Clase `Grid`
Maneja la cuadrícula:
- **Atributos**: tamaño, matriz de nodos, inicio, final
- **Métodos**: 
  - `get_node()` - Obtener nodo por coordenadas
  - `get_neighbors()` - Obtener vecinos válidos con costos
  - `reset_search()` - Resetear para nueva búsqueda

### Clase `AStar`
Implementa el algoritmo:
- **`manhattan_distance()`** - Calcula heurística
- **`reconstruct_path()`** - Reconstruye camino final
- **`search()`** - Ejecuta el algoritmo A*

### Clase Visualizer
Maneja la interfaz (diferente en cada versión):
- **Pygame**: `AStarVisualizer` con eventos y renderizado
- **Consola**: `ConsoleVisualizer` con inputs y prints

---

## 📊 Comparación de Versiones

| Característica | Pygame | Consola |
|----------------|--------|---------|
| **Interfaz** | Gráfica interactiva | Texto ASCII |
| **Dependencias** | Pygame | Ninguna |
| **Interactividad** | Mouse + Teclado | Entrada de texto |
| **Visualización** | Animación en tiempo real | Grid estático |
| **Portabilidad** | Requiere entorno gráfico | Funciona en cualquier terminal |
| **Facilidad de uso** | Muy intuitivo | Requiere coordenadas |
| **Educativo** | Excelente para ver proceso | Excelente para entender lógica |

---

## 🎯 Casos de Uso

### Pygame - Ideal para:
- 🎓 Enseñanza visual de algoritmos
- 🎮 Prototipos de juegos con pathfinding
- 🔬 Experimentación interactiva
- 📊 Demostraciones y presentaciones

### Consola - Ideal para:
- 🖥️ Servidores sin entorno gráfico
- 📝 Automatización y scripts
- 🔍 Debugging y análisis
- 💡 Aprendizaje de la lógica pura
- 🚀 Integración en sistemas backend

---

## 🧪 Ejemplos de Configuración

### Laberinto Simple (15x15)
```
Inicio: (0, 0)
Final: (14, 14)
Obstáculos aleatorios: 30%
```

### Pasillo Estrecho (20x20)
```
Inicio: (0, 0)
Final: (19, 19)
Obstáculos: crear un pasillo largo y estrecho
```

### Sin Solución (10x10)
```
Inicio: (0, 0)
Final: (9, 9)
Obstáculos: crear una pared que divida el grid completamente
```

---

## 📚 Referencias y Recursos

### Algoritmo A*
- **Publicación original**: Hart, P. E., Nilsson, N. J., & Raphael, B. (1968)
- **Complejidad temporal**: O(b^d) donde b=branching factor, d=profundidad
- **Complejidad espacial**: O(b^d)
- **Optimalidad**: Garantizada con heurística admisible

### Heurística Manhattan
- **Admisible**: Nunca sobreestima el costo real
- **Consistente**: Cumple desigualdad triangular
- **Óptima para grids**: Con movimiento ortogonal (4 direcciones)

### Recursos Adicionales
- [Wikipedia: A* search algorithm](https://en.wikipedia.org/wiki/A*_search_algorithm)
- [Red Blob Games: Introduction to A*](https://www.redblobgames.com/pathfinding/a-star/introduction.html)
- [Theory.stanford.edu: A* Heuristics](http://theory.stanford.edu/~amitp/GameProgramming/Heuristics.html)

---

## 🔧 Personalización

### Cambiar Tamaño del Grid (Pygame)

```python
# En astar_pygame.py, línea 22:
GRID_SIZE = 30  # Cambiar a tu valor preferido (10-50)
```

### Cambiar Tamaño de Celdas (Pygame)

```python
# En astar_pygame.py, línea 23:
CELL_SIZE = 20  # Píxeles por celda
```

### Ajustar Velocidad de Animación (Pygame)

```python
# En astar_pygame.py, método execute_astar(), buscar:
pygame.time.delay(10)  # Milisegundos de pausa
```

### Modificar Densidad de Obstáculos

```python
# En ambos archivos, método add_random_obstacles():
density = 0.3  # 30% del grid serán obstáculos
```

---

## 🐛 Solución de Problemas

### Pygame no se instala
```bash
# Windows
python -m pip install --upgrade pip
pip install pygame

# Mac/Linux
pip3 install pygame
```

### La ventana de Pygame no responde
- Asegúrate de no tener loops infinitos en el código
- Verifica que el evento `pygame.QUIT` esté manejado

### "No se encontró camino" en consola
- Verifica que inicio y fin no estén bloqueados
- Asegúrate de que existe un camino válido
- Reduce la cantidad de obstáculos

### Rendimiento lento con grids grandes
- Reduce el tamaño del grid (< 50x50)
- En Pygame, aumenta el delay de animación
- En consola, desactiva el modo verbose

---

## 💡 Mejoras Futuras Posibles

- [ ] Implementar otros algoritmos (Dijkstra, BFS, Greedy)
- [ ] Añadir diferentes heurísticas (Euclidiana, Chebyshev)
- [ ] Soporte para terrenos con diferentes costos
- [ ] Guardar/cargar configuraciones de grid
- [ ] Modo de comparación de múltiples algoritmos
- [ ] Estadísticas detalladas y gráficos
- [ ] Exportar caminos a JSON/CSV
- [ ] Soporte para múltiples agentes

---

## 📄 Licencia

Este código es de uso educativo y libre. Siéntete libre de modificarlo y adaptarlo a tus necesidades.

---

## 👨‍💻 Autor

Implementación completa del algoritmo A* con dos versiones complementarias.
Desarrollado como material educativo para aprendizaje de algoritmos de pathfinding.

---

## 🙏 Agradecimientos

- A Peter Hart, Nils Nilsson y Bertram Raphael por el algoritmo A*
- A la comunidad de Pygame por la excelente librería
- A todos los recursos educativos de pathfinding en línea

---

**¡Feliz pathfinding! 🎯🚀**
