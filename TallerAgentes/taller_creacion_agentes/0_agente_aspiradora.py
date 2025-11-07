import random
import time
import os

# Parámetros del mundo
N = 10  # Tamaño de la cuadrícula
TIEMPO_SIMULACION = 60  # segundos

# Símbolos del mundo
VACIO = " . "
OBSTACULO = " X "
BASURA = " B "
ASPIRADORA = " A "

# Crear el mundo vacío
def crear_mundo(n):
    return [[VACIO for _ in range(n)] for _ in range(n)]

# Insertar obstáculos aleatorios
def poner_obstaculos(mundo, cantidad=15):
    for _ in range(cantidad):
        x, y = random.randint(0, N-1), random.randint(0, N-1)
        mundo[x][y] = OBSTACULO

# Insertar basura aleatoria
def poner_basura(mundo, cantidad=10):
    for _ in range(cantidad):
        x, y = random.randint(0, N-1), random.randint(0, N-1)
        if mundo[x][y] == VACIO:  # No poner sobre obstáculo
            mundo[x][y] = BASURA

# Mostrar el mundo en pantalla
def mostrar_mundo(mundo, aspiradora_pos, basura_recogida, tiempo_restante):
    os.system("cls" if os.name == "nt" else "clear")  # limpiar pantalla
    for i in range(N):
        for j in range(N):
            if (i, j) == aspiradora_pos:
                print(ASPIRADORA, end="")
            else:
                print(mundo[i][j], end="")
        print()
    print(f"\n🧹 Basura recogida: {basura_recogida}")
    print(f"⏳ Tiempo restante: {tiempo_restante:.1f} segundos")

# Movimiento de la aspiradora
def mover(aspiradora_pos, mundo):
    direcciones = [(-1,0),(1,0),(0,-1),(0,1)]  # arriba, abajo, izquierda, derecha
    random.shuffle(direcciones)
    for dx, dy in direcciones:
        nueva_x = aspiradora_pos[0] + dx
        nueva_y = aspiradora_pos[1] + dy
        # Verificar límites y obstáculos
        if 0 <= nueva_x < N and 0 <= nueva_y < N:
            if mundo[nueva_x][nueva_y] != OBSTACULO:
                return (nueva_x, nueva_y)
    return aspiradora_pos  # Si no puede moverse, se queda

# --- Simulación principal ---
mundo = crear_mundo(N)
poner_obstaculos(mundo, cantidad=20)
poner_basura(mundo, cantidad=15)

# Posición inicial de la aspiradora
aspiradora_pos = (random.randint(0, N-1), random.randint(0, N-1))
while mundo[aspiradora_pos[0]][aspiradora_pos[1]] == OBSTACULO:
    aspiradora_pos = (random.randint(0, N-1), random.randint(0, N-1))

basura_recogida = 0
inicio = time.time()

while time.time() - inicio < TIEMPO_SIMULACION:
    # Recolectar basura
    if mundo[aspiradora_pos[0]][aspiradora_pos[1]] == BASURA:
        basura_recogida += 1
        mundo[aspiradora_pos[0]][aspiradora_pos[1]] = VACIO

    # Mostrar mundo
    tiempo_restante = TIEMPO_SIMULACION - (time.time() - inicio)
    mostrar_mundo(mundo, aspiradora_pos, basura_recogida, tiempo_restante)

    # Mover aspiradora
    aspiradora_pos = mover(aspiradora_pos, mundo)

    time.sleep(0.5)  # velocidad del agente

print("\n✅ Simulación terminada.")
print(f"🧹 Basura total recogida: {basura_recogida}")
