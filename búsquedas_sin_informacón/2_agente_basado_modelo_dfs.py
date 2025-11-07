import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np
from collections import deque
import random
import time
import tkinter as tk
from tkinter import messagebox, simpledialog
from PIL import Image, ImageEnhance, ImageFilter
import cv2
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

# Dimensiones de la cuadrícula (se definirá dinámicamente)
N = 15

class FloreProcessor:
    """Clase para procesamiento de imágenes de flores"""
    
    @staticmethod
    def mejorar_imagen_flor(imagen_path=None):
        """Aplica ecualización de histograma para mejorar flores subexpuestas"""
        try:
            # Si no hay imagen, crear una imagen sintética de flor
            if imagen_path is None:
                # Crear imagen sintética de flor mejorada
                img_array = np.random.randint(50, 200, (32, 32, 3), dtype=np.uint8)
                # Aplicar patrón de flor
                center = (16, 16)
                for i in range(32):
                    for j in range(32):
                        dist = np.sqrt((i-center[0])**2 + (j-center[1])**2)
                        if dist < 8:
                            img_array[i, j] = [255, 200, 100]  # Centro amarillo
                        elif dist < 12:
                            img_array[i, j] = [255, 100, 150]  # Pétalos rosa
                
                # Convertir a PIL para procesamiento
                img = Image.fromarray(img_array)
            else:
                img = Image.open(imagen_path)
            
            # Aplicar ecualización de histograma
            enhancer = ImageEnhance.Contrast(img)
            img_enhanced = enhancer.enhance(1.5)
            
            # Aplicar filtro de nitidez
            img_enhanced = img_enhanced.filter(ImageFilter.SHARPEN)
            
            return img_enhanced
        except:
            # En caso de error, retornar una imagen sintética
            return FloreProcessor.crear_flor_sintetica()
    
    @staticmethod
    def crear_flor_sintetica():
        """Crea una imagen sintética de flor"""
        img_array = np.zeros((32, 32, 3), dtype=np.uint8)
        center = (16, 16)
        for i in range(32):
            for j in range(32):
                dist = np.sqrt((i-center[0])**2 + (j-center[1])**2)
                if dist < 6:
                    img_array[i, j] = [255, 255, 0]  # Centro amarillo
                elif dist < 10:
                    img_array[i, j] = [255, 0, 100]  # Pétalos
        return Image.fromarray(img_array)
    
    @staticmethod
    def clasificar_flor(posicion):
        """Clasifica el tipo de flor basado en la posición"""
        tipos_flores = ['Rosa', 'Girasol', 'Tulipán', 'Margarita', 'Orquídea']
        # Usar la posición como semilla para consistencia
        random.seed(posicion[0] * 100 + posicion[1])
        return random.choice(tipos_flores)

# Construcción del mundo con diccionario
def crear_mundo(n, num_obstaculos=None, num_flores=None, inicio=None, meta=None):
    if num_obstaculos is None:
        num_obstaculos = max(10, n * n // 8)  # Ajustar obstáculos según tamaño
    if num_flores is None:
        num_flores = max(5, n * n // 15)  # Ajustar flores según tamaño
    
    mundo = {}
    for i in range(n):
        for j in range(n):
            mundo[(i, j)] = " "  # espacio vacío

    # Flores aleatorias (identificables por la abeja)
    flores_colocadas = set()
    for _ in range(num_flores):
        while True:
            x, y = random.randint(0, n-1), random.randint(0, n-1)
            if (x, y) not in flores_colocadas:
                mundo[(x, y)] = "F"  # Flor
                flores_colocadas.add((x, y))
                break

    # Obstáculos aleatorios
    for _ in range(num_obstaculos):
        while True:
            x, y = random.randint(0, n-1), random.randint(0, n-1)
            if mundo[(x, y)] == " ":
                mundo[(x, y)] = "X"  # obstáculo
                break

    # Definir inicio y meta
    if inicio is None:
        inicio = (0, 0)
    if meta is None:
        meta = (n-1, n-1)
    
    # Asegurar que inicio y meta están libres
    mundo[inicio] = "S"  # Start
    mundo[meta] = "G"    # Goal

    return mundo, inicio, meta, flores_colocadas

# DFS para encontrar un camino
def dfs(mundo, inicio, meta, n):
    stack = [(inicio, [inicio], set())]
    visitados = set()
    flores_encontradas = set()

    while stack:
        (actual, path, flores_en_path) = stack.pop()
        if actual in visitados:
            continue
        visitados.add(actual)
        
        # Si encontramos una flor, la registramos
        if mundo[actual] == "F":
            flores_en_path = flores_en_path.copy()
            flores_en_path.add(actual)
            flores_encontradas.add(actual)

        if actual == meta:
            return path, flores_en_path

        x, y = actual
        # Movimientos: arriba, abajo, izquierda, derecha
        vecinos = [(x+1, y), (x-1, y), (x, y+1), (x, y-1)]
        random.shuffle(vecinos)  # Agregar aleatoriedad para exploración
        
        for nx, ny in vecinos:
            if 0 <= nx < n and 0 <= ny < n:
                if mundo[(nx, ny)] != "X" and (nx, ny) not in visitados:
                    stack.append(((nx, ny), path + [(nx, ny)], flores_en_path))
    return None, set()

# BFS para encontrar un camino
def bfs(mundo, inicio, meta, n):
    queue = deque([(inicio, [inicio], set())])
    visitados = set([inicio])
    flores_encontradas = set()

    while queue:
        (actual, path, flores_en_path) = queue.popleft()
        
        # Si encontramos una flor, la registramos
        if mundo[actual] == "F":
            flores_en_path = flores_en_path.copy()
            flores_en_path.add(actual)
            flores_encontradas.add(actual)

        if actual == meta:
            return path, flores_en_path

        x, y = actual
        # Movimientos: arriba, abajo, izquierda, derecha
        vecinos = [(x+1, y), (x-1, y), (x, y+1), (x, y-1)]
        
        for nx, ny in vecinos:
            if 0 <= nx < n and 0 <= ny < n:
                if mundo[(nx, ny)] != "X" and (nx, ny) not in visitados:
                    visitados.add((nx, ny))
                    queue.append(((nx, ny), path + [(nx, ny)], flores_en_path))
    return None, set()

class AbejaSimulador:
    def __init__(self, master):
        self.master = master
        self.master.title("🐝 Simulador de Abeja Inteligente - DFS vs BFS")
        self.master.geometry("1200x800")
        
        self.n = 15
        self.mundo = None
        self.inicio = None
        self.meta = None
        self.flores_en_mundo = set()
        self.resultados = {}
        
        self.crear_interfaz()
        
    def crear_interfaz(self):
        # Frame principal
        main_frame = tk.Frame(self.master)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Frame de controles
        control_frame = tk.Frame(main_frame)
        control_frame.pack(side=tk.TOP, fill=tk.X, padx=10, pady=5)
        
        # Botones de control
        tk.Button(control_frame, text="🔄 Nuevo Mundo", command=self.nuevo_mundo, 
                 bg="lightblue", font=('Arial', 10, 'bold')).pack(side=tk.LEFT, padx=5)
        
        tk.Button(control_frame, text="📍 Definir Inicio", command=self.definir_inicio,
                 bg="lightgreen", font=('Arial', 10, 'bold')).pack(side=tk.LEFT, padx=5)
        
        tk.Button(control_frame, text="🎯 Definir Meta", command=self.definir_meta,
                 bg="lightcoral", font=('Arial', 10, 'bold')).pack(side=tk.LEFT, padx=5)
        
        tk.Button(control_frame, text="🔍 Ejecutar DFS", command=self.ejecutar_dfs,
                 bg="yellow", font=('Arial', 10, 'bold')).pack(side=tk.LEFT, padx=5)
        
        tk.Button(control_frame, text="🌊 Ejecutar BFS", command=self.ejecutar_bfs,
                 bg="cyan", font=('Arial', 10, 'bold')).pack(side=tk.LEFT, padx=5)
        
        tk.Button(control_frame, text="📊 Comparar", command=self.mostrar_comparacion,
                 bg="orange", font=('Arial', 10, 'bold')).pack(side=tk.LEFT, padx=5)
        
        # Frame para tamaño
        size_frame = tk.Frame(control_frame)
        size_frame.pack(side=tk.RIGHT)
        tk.Label(size_frame, text="Tamaño:").pack(side=tk.LEFT)
        self.size_var = tk.StringVar(value=str(self.n))
        tk.Entry(size_frame, textvariable=self.size_var, width=5).pack(side=tk.LEFT)
        
        # Frame para visualización
        viz_frame = tk.Frame(main_frame)
        viz_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        # Configurar matplotlib
        self.fig, self.ax = plt.subplots(figsize=(10, 8))
        self.canvas = FigureCanvasTkAgg(self.fig, viz_frame)
        self.canvas.get_tk_widget().pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        # Frame de información
        info_frame = tk.Frame(viz_frame)
        info_frame.pack(side=tk.RIGHT, fill=tk.Y, padx=10)
        
        self.info_text = tk.Text(info_frame, width=30, height=20, font=('Courier', 9))
        self.info_text.pack(fill=tk.BOTH, expand=True)
        
        # Inicializar mundo
        self.nuevo_mundo()
    
    def nuevo_mundo(self):
        try:
            self.n = int(self.size_var.get())
            if self.n < 5 or self.n > 25:
                raise ValueError
        except:
            self.n = 15
            self.size_var.set("15")
        
        self.mundo, self.inicio, self.meta, self.flores_en_mundo = crear_mundo(self.n)
        self.resultados = {}
        self.actualizar_info("🌍 Nuevo mundo generado!\n")
        self.dibujar_mundo()
    
    def definir_inicio(self):
        try:
            pos = simpledialog.askstring("Punto de Inicio", 
                                       f"Ingrese coordenadas (x,y) separadas por coma (0-{self.n-1}):")
            if pos:
                x, y = map(int, pos.split(','))
                if 0 <= x < self.n and 0 <= y < self.n:
                    self.mundo[self.inicio] = " "  # Limpiar posición anterior
                    self.inicio = (x, y)
                    self.mundo[self.inicio] = "S"
                    self.dibujar_mundo()
                    self.actualizar_info(f"📍 Inicio definido en: {self.inicio}\n")
        except:
            messagebox.showerror("Error", "Coordenadas inválidas")
    
    def definir_meta(self):
        try:
            pos = simpledialog.askstring("Meta (Enjambre)", 
                                       f"Ingrese coordenadas (x,y) separadas por coma (0-{self.n-1}):")
            if pos:
                x, y = map(int, pos.split(','))
                if 0 <= x < self.n and 0 <= y < self.n:
                    self.mundo[self.meta] = " "  # Limpiar posición anterior
                    self.meta = (x, y)
                    self.mundo[self.meta] = "G"
                    self.dibujar_mundo()
                    self.actualizar_info(f"🎯 Meta definida en: {self.meta}\n")
        except:
            messagebox.showerror("Error", "Coordenadas inválidas")
    
    def ejecutar_dfs(self):
        self.actualizar_info("🔍 Ejecutando DFS...\n")
        start_time = time.time()
        camino, flores_encontradas = dfs(self.mundo, self.inicio, self.meta, self.n)
        end_time = time.time()
        
        if camino:
            self.resultados['DFS'] = {
                'camino': camino,
                'flores': flores_encontradas,
                'distancia': len(camino) - 1,
                'tiempo': end_time - start_time
            }
            self.actualizar_info(f"✅ DFS completado!\n")
            self.actualizar_info(f"   Distancia: {len(camino)-1}\n")
            self.actualizar_info(f"   Flores: {len(flores_encontradas)}\n")
            self.actualizar_info(f"   Tiempo: {end_time-start_time:.3f}s\n\n")
            self.animar_camino(camino, flores_encontradas, "DFS - Búsqueda en Profundidad")
        else:
            messagebox.showwarning("DFS", "No se encontró camino")
    
    def ejecutar_bfs(self):
        self.actualizar_info("🌊 Ejecutando BFS...\n")
        start_time = time.time()
        camino, flores_encontradas = bfs(self.mundo, self.inicio, self.meta, self.n)
        end_time = time.time()
        
        if camino:
            self.resultados['BFS'] = {
                'camino': camino,
                'flores': flores_encontradas,
                'distancia': len(camino) - 1,
                'tiempo': end_time - start_time
            }
            self.actualizar_info(f"✅ BFS completado!\n")
            self.actualizar_info(f"   Distancia: {len(camino)-1}\n")
            self.actualizar_info(f"   Flores: {len(flores_encontradas)}\n")
            self.actualizar_info(f"   Tiempo: {end_time-start_time:.3f}s\n\n")
            self.animar_camino(camino, flores_encontradas, "BFS - Búsqueda en Amplitud")
        else:
            messagebox.showwarning("BFS", "No se encontró camino")
    
    def dibujar_mundo(self, camino=None, flores_recolectadas=None, titulo="Mundo de la Abeja"):
        self.ax.clear()
        
        # Dibujar celdas del mundo
        for i in range(self.n):
            for j in range(self.n):
                valor = self.mundo[(i, j)]
                
                if valor == "X":
                    color = "black"
                    symbol = "⬛"
                elif valor == "F":
                    color = "pink" if flores_recolectadas and (i, j) in flores_recolectadas else "lightgreen"
                    symbol = "🌸"
                elif (i, j) == self.inicio:
                    color = "lightblue"
                    symbol = "🏠"
                elif (i, j) == self.meta:
                    color = "gold"
                    symbol = "🏆"
                else:
                    color = "white"
                    symbol = ""
                
                rect = patches.Rectangle((j, self.n-1-i), 1, 1, linewidth=1, 
                                       edgecolor="gray", facecolor=color, alpha=0.8)
                self.ax.add_patch(rect)
                
                if symbol:
                    self.ax.text(j+0.5, self.n-1-i+0.5, symbol, ha="center", va="center", fontsize=10)
        
        # Dibujar camino si existe
        if camino:
            for i in range(len(camino)-1):
                start = camino[i]
                end = camino[i+1]
                self.ax.plot([start[1]+0.5, end[1]+0.5], 
                           [self.n-1-start[0]+0.5, self.n-1-end[0]+0.5], 
                           'r-', linewidth=2, alpha=0.7)
        
        self.ax.set_xlim(0, self.n)
        self.ax.set_ylim(0, self.n)
        self.ax.set_xticks([])
        self.ax.set_yticks([])
        self.ax.set_aspect('equal')
        self.ax.set_title(titulo, fontsize=14, fontweight='bold')
        self.canvas.draw()
    
    def animar_camino(self, camino, flores_encontradas, titulo):
        for i, paso in enumerate(camino):
            self.dibujar_mundo(camino[:i+1], flores_encontradas, f"{titulo} - Paso {i+1}/{len(camino)}")
            
            # Dibujar abeja en posición actual
            self.ax.text(paso[1]+0.5, self.n-1-paso[0]+0.5, "🐝", 
                        ha="center", va="center", fontsize=16, 
                        bbox=dict(boxstyle="round,pad=0.3", facecolor="yellow", alpha=0.8))
            
            # Si encontramos una flor, mostrar procesamiento
            if paso in flores_encontradas:
                tipo_flor = FloreProcessor.clasificar_flor(paso)
                self.actualizar_info(f"🌸 Flor {tipo_flor} encontrada en {paso}\n")
                self.actualizar_info(f"   Aplicando ecualización de histograma...\n")
                
                # Simular procesamiento de imagen
                FloreProcessor.mejorar_imagen_flor()
            
            self.canvas.draw()
            self.master.update()
            time.sleep(0.5)
    
    def mostrar_comparacion(self):
        if len(self.resultados) < 2:
            messagebox.showwarning("Comparación", "Ejecute ambos algoritmos (DFS y BFS) para comparar")
            return
        
        # Crear ventana de comparación
        comp_window = tk.Toplevel(self.master)
        comp_window.title("📊 Comparación DFS vs BFS")
        comp_window.geometry("600x400")
        
        # Crear figura de comparación
        fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(12, 8))
        
        # Gráfico 1: Distancia recorrida
        algoritmos = list(self.resultados.keys())
        distancias = [self.resultados[alg]['distancia'] for alg in algoritmos]
        ax1.bar(algoritmos, distancias, color=['red', 'blue'])
        ax1.set_title('Distancia Recorrida')
        ax1.set_ylabel('Pasos')
        
        # Gráfico 2: Flores recolectadas
        flores = [len(self.resultados[alg]['flores']) for alg in algoritmos]
        ax2.bar(algoritmos, flores, color=['green', 'orange'])
        ax2.set_title('Flores Recolectadas')
        ax2.set_ylabel('Cantidad')
        
        # Gráfico 3: Tiempo de ejecución
        tiempos = [self.resultados[alg]['tiempo'] for alg in algoritmos]
        ax3.bar(algoritmos, tiempos, color=['purple', 'brown'])
        ax3.set_title('Tiempo de Ejecución')
        ax3.set_ylabel('Segundos')
        
        # Gráfico 4: Eficiencia (flores/distancia)
        eficiencia = [flores[i]/max(distancias[i], 1) for i in range(len(algoritmos))]
        ax4.bar(algoritmos, eficiencia, color=['cyan', 'magenta'])
        ax4.set_title('Eficiencia (Flores/Distancia)')
        ax4.set_ylabel('Ratio')
        
        plt.tight_layout()
        
        canvas_comp = FigureCanvasTkAgg(fig, comp_window)
        canvas_comp.get_tk_widget().pack(fill=tk.BOTH, expand=True)
        
        # Análisis textual
        analysis_text = tk.Text(comp_window, height=8)
        analysis_text.pack(fill=tk.X, padx=10, pady=5)
        
        analysis = self.generar_analisis_comparativo()
        analysis_text.insert(tk.END, analysis)
        analysis_text.config(state=tk.DISABLED)
    
    def generar_analisis_comparativo(self):
        dfs_res = self.resultados.get('DFS', {})
        bfs_res = self.resultados.get('BFS', {})
        
        analysis = "=== ANÁLISIS COMPARATIVO DFS vs BFS ===\n\n"
        
        if dfs_res and bfs_res:
            analysis += f"DFS - Distancia: {dfs_res['distancia']}, Flores: {len(dfs_res['flores'])}, Tiempo: {dfs_res['tiempo']:.3f}s\n"
            analysis += f"BFS - Distancia: {bfs_res['distancia']}, Flores: {len(bfs_res['flores'])}, Tiempo: {bfs_res['tiempo']:.3f}s\n\n"
            
            # Determinar ganador en cada categoría
            if dfs_res['distancia'] < bfs_res['distancia']:
                analysis += "🏃 DFS encontró un camino más corto\n"
            elif bfs_res['distancia'] < dfs_res['distancia']:
                analysis += "🏃 BFS encontró un camino más corto\n"
            else:
                analysis += "🏃 Ambos encontraron caminos de igual longitud\n"
            
            if len(dfs_res['flores']) > len(bfs_res['flores']):
                analysis += "🌸 DFS recolectó más flores\n"
            elif len(bfs_res['flores']) > len(dfs_res['flores']):
                analysis += "🌸 BFS recolectó más flores\n"
            else:
                analysis += "🌸 Ambos recolectaron la misma cantidad de flores\n"
            
            analysis += "\nCONCLUSIÓN:\n"
            analysis += "• BFS garantiza el camino más corto\n"
            analysis += "• DFS puede encontrar soluciones más rápido en algunos casos\n"
            analysis += "• La recolección de flores depende de la distribución en el mundo\n"
        
        return analysis
    
    def actualizar_info(self, texto):
        self.info_text.insert(tk.END, texto)
        self.info_text.see(tk.END)
        self.master.update()

# Programa principal
if __name__ == "__main__":
    # Crear aplicación principal
    root = tk.Tk()
    
    # Manejar cierre de la aplicación
    def on_closing():
        try:
            plt.close('all')
        except:
            pass
        root.destroy()
    
    root.protocol("WM_DELETE_WINDOW", on_closing)
    
    try:
        # Crear simulador
        simulador = AbejaSimulador(root)
        
        # Mostrar mensaje de bienvenida
        messagebox.showinfo("🐝 Simulador de Abeja Inteligente", 
                           "¡Bienvenido al simulador!\n\n" +
                           "Características principales:\n" +
                           "• Mundo con obstáculos y flores aleatorias\n" +
                           "• Definición dinámica de inicio y meta\n" +
                           "• Algoritmos DFS y BFS\n" +
                           "• Procesamiento de imágenes de flores\n" +
                           "• Comparación visual de estrategias\n" +
                           "• Registro de puntajes y análisis\n\n" +
                           "¡Comience generando un nuevo mundo!")
        
        # Ejecutar aplicación
        root.mainloop()
        
    except Exception as e:
        messagebox.showerror("Error", f"Error al iniciar la aplicación: {str(e)}")
        print(f"Error detallado: {e}")
        
        # Fallback: versión simplificada por consola
        print("\n=== MODO CONSOLA (Fallback) ===")
        print("Ejecutando versión simplificada...")
        
        mundo, inicio, meta, flores = crear_mundo(N)
        print(f"Mundo creado: {N}x{N} con {len(flores)} flores")
        
        # Ejecutar DFS
        print("\nEjecutando DFS...")
        camino_dfs, flores_dfs = dfs(mundo, inicio, meta, N)
        if camino_dfs:
            print(f"DFS - Distancia: {len(camino_dfs)-1}, Flores: {len(flores_dfs)}")
        
        # Ejecutar BFS
        print("Ejecutando BFS...")
        camino_bfs, flores_bfs = bfs(mundo, inicio, meta, N)
        if camino_bfs:
            print(f"BFS - Distancia: {len(camino_bfs)-1}, Flores: {len(flores_bfs)}")
        
        # Comparación simple
        if camino_dfs and camino_bfs:
            print("\n=== COMPARACIÓN ===")
            print(f"DFS: {len(camino_dfs)-1} pasos, {len(flores_dfs)} flores")
            print(f"BFS: {len(camino_bfs)-1} pasos, {len(flores_bfs)} flores")
            if len(camino_bfs) <= len(camino_dfs):
                print("BFS encontró el camino óptimo")
            else:
                print("DFS fue más eficiente en este caso")
