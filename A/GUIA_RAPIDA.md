# 📋 Guía de Uso Rápido - A* Pathfinding

## 🚀 Inicio Rápido

### Opción 1: Versión Consola (Sin instalaciones)

```bash
python astar_console.py
```

**Pasos:**
1. Ingrese tamaño de grid (ejemplo: `15`)
2. Defina inicio (ejemplo: `0` y `0`)
3. Defina final (ejemplo: `14` y `14`)
4. Añada obstáculos:
   - Manual: `5,3` `5,4` `5,5` ... `fin`
   - Aleatorio: `random`
5. Presione ENTER para ejecutar
6. Vea el resultado con camino marcado

### Opción 2: Versión Pygame (Requiere instalación)

**Instalar Pygame:**
```bash
pip install pygame
```

**Ejecutar:**
```bash
python astar_pygame.py
```

**Pasos:**
1. Click izquierdo → Define INICIO (verde)
2. Click izquierdo → Define FIN (rojo)
3. Click izquierdo + arrastrar → Dibuja OBSTÁCULOS
4. ESPACIO → Ejecuta A*
5. Observa la animación y resultado

---

## 🎯 Ejemplos Predefinidos

### Ejemplo 1: Laberinto Simple

```python
# Grid: 15x15
# Inicio: (0, 0)
# Final: (14, 14)

# Obstáculos - Crear un laberinto en forma de Z:
Fila 5: columnas 2-12
Fila 10: columnas 2-12
```

**En consola:**
```
Tamaño: 15
Inicio: 0, 0
Final: 14, 14
Obstáculos: 5,2 5,3 5,4 5,5 5,6 5,7 5,8 5,9 5,10 5,11 5,12
            10,2 10,3 10,4 10,5 10,6 10,7 10,8 10,9 10,10 10,11 10,12
            fin
```

### Ejemplo 2: Pasillo Estrecho

```python
# Grid: 20x20
# Inicio: (0, 0)
# Final: (19, 19)

# Crear paredes con un pasillo estrecho
```

### Ejemplo 3: Obstáculos Aleatorios

```python
# Cualquier tamaño de grid
# En consola: escribir 'random' cuando pida obstáculos
# En Pygame: presionar 'R'
```

---

## 🎨 Interpretando los Resultados

### Métricas Importantes

1. **Longitud del Camino**: Número de nodos en el camino
2. **Costo Total**: Suma de costos de movimiento
   - Recto = 10, Diagonal = 14
3. **Nodos Explorados**: Eficiencia del algoritmo

### Ejemplo de Análisis

```
Camino encontrado: 13 pasos
Costo total: 144
Nodos explorados: 25

Análisis:
- 13 pasos = distancia en nodos desde inicio a fin
- Costo 144 = aproximadamente 10 pasos rectos + 3 diagonales
  (10×10 + 3×14 = 100 + 42 = 142 ≈ 144)
- 25 nodos explorados = el algoritmo visitó 25 celdas antes de encontrar el camino
```

---

## 🔧 Casos de Prueba

### Prueba 1: Camino Directo
```
Grid: 10x10
Inicio: (0,0)
Fin: (9,9)
Obstáculos: Ninguno

Resultado Esperado:
- Camino diagonal directo
- Longitud: 10 nodos
- Costo: 126 (9 movimientos diagonales)
```

### Prueba 2: Rodeo Necesario
```
Grid: 10x10
Inicio: (0,0)
Fin: (9,9)
Obstáculos: Pared diagonal completa en el medio

Resultado Esperado:
- Camino que rodea la pared
- Longitud > 10 nodos
- Costo > 126
```

### Prueba 3: Sin Solución
```
Grid: 10x10
Inicio: (0,0)
Fin: (9,9)
Obstáculos: Pared completa que divide el grid

Resultado Esperado:
- "No se encontró camino"
- Nodos explorados < 50 (se detiene al agotar opciones)
```

---

## 📊 Comparación de Rendimiento

### Grid Pequeño (10x10)
- **Tiempo**: < 0.1 segundos
- **Memoria**: Mínima
- **Nodos típicos explorados**: 10-30

### Grid Mediano (30x30)
- **Tiempo**: < 0.5 segundos
- **Memoria**: Baja
- **Nodos típicos explorados**: 50-200

### Grid Grande (50x50)
- **Tiempo**: 1-3 segundos
- **Memoria**: Moderada
- **Nodos típicos explorados**: 200-1000

---

## 💡 Consejos y Trucos

### Para Mejores Resultados

1. **Tamaño Óptimo**: 15-30 para visualización clara
2. **Densidad de Obstáculos**: 20-30% del grid
3. **Distribución**: Obstáculos dispersos funcionan mejor que bloques grandes

### Experimentar con Casos Interesantes

1. **Diagonal Bloqueada**: Crear obstáculos que obliguen a rodear
2. **Múltiples Caminos**: Comparar cuál elige A*
3. **Laberintos**: Diseñar laberintos complejos
4. **Camino Imposible**: Verificar que detecta sin solución

### Debugging

**Si el camino parece subóptimo:**
- Verifica que la heurística esté funcionando (Manhattan)
- Confirma los costos de movimiento (10 recto, 14 diagonal)
- Revisa que no haya obstáculos ocultos

**Si es muy lento:**
- Reduce el tamaño del grid
- Disminuye la densidad de obstáculos
- En Pygame, aumenta el delay de animación

---

## 🎓 Ejercicios Didácticos

### Ejercicio 1: Comparar Heurísticas
Modifica el código para usar distancia Euclidiana:
```python
def euclidean_distance(node1, node2):
    dx = node1.row - node2.row
    dy = node1.col - node2.col
    return int(((dx**2 + dy**2) ** 0.5) * COST_STRAIGHT)
```

### Ejercicio 2: Visualizar Lista Abierta
Añade impresión de la lista abierta en cada iteración (consola)

### Ejercicio 3: Estadísticas Detalladas
Añade contador de:
- Nodos añadidos a lista abierta
- Nodos añadidos a lista cerrada
- Número de veces que se actualiza un nodo

### Ejercicio 4: Comparar con Dijkstra
Modifica para h(n) = 0 y compara resultados

---

## 🐛 Problemas Comunes

### "No se encontró camino"
✓ **Verificar:**
- Inicio y fin son válidos
- Existe camino físico
- No hay obstáculos bloqueando completamente

### Pygame no abre ventana
✓ **Soluciones:**
- Reinstalar Pygame: `pip install --upgrade pygame`
- Verificar drivers gráficos
- Probar con grid más pequeño

### Camino atraviesa obstáculos
✓ **Esto NO debería pasar**
- Verificar método `get_neighbors()`
- Confirmar que obstáculos están marcados correctamente

### Diagonal "corta esquinas"
✓ **Verificar restricción:**
- El código debe revisar celdas adyacentes antes de permitir diagonal
- Ver método `get_neighbors()` líneas de verificación diagonal

---

## 📝 Comandos Útiles

### Pygame
```
R         → Obstáculos aleatorios
C         → Limpiar grid
ESPACIO   → Ejecutar A*
ESC       → Cerrar (o X en ventana)
```

### Consola
```
random    → Obstáculos aleatorios (al pedir obstáculos)
fin       → Terminar entrada de obstáculos
s/n       → Modo verbose / Mostrar explorados
1/2       → Nuevo mundo / Salir (al final)
```

---

## 🎯 Próximos Pasos

1. ✅ Ejecuta `test_astar.py` para prueba rápida
2. ✅ Prueba `astar_console.py` con configuración manual
3. ✅ Instala Pygame y prueba `astar_pygame.py`
4. ✅ Experimenta con diferentes configuraciones
5. ✅ Lee `README_ASTAR.md` para detalles técnicos
6. ✅ Modifica el código para personalizarlo

---

**¡Disfruta explorando el algoritmo A*! 🚀**
