"""
Script para probar la instalación de Pygame
"""

try:
    import pygame
    print("✓ Pygame está instalado correctamente")
    print(f"✓ Versión: {pygame.version.ver}")
    print("\nPara ejecutar el visualizador A* con Pygame:")
    print("  python astar_pygame.py")
except ImportError:
    print("✗ Pygame no está instalado")
    print("\nPara instalar Pygame, ejecute:")
    print("  pip install pygame")
