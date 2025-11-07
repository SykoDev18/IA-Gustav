#!/usr/bin/env python3
"""
Convertidor de Imagen a Código Octave
Convierte cualquier imagen a código Octave con matrices RGB
"""

import numpy as np
from PIL import Image
import os
import sys

def image_to_octave_code(image_path, output_file=None, max_size=50, add_text=None):
    """
    Convierte una imagen a código Octave con matrices RGB
    
    Args:
        image_path: Ruta de la imagen de entrada
        output_file: Archivo .m de salida (opcional)
        max_size: Tamaño máximo en píxeles (redimensiona si es mayor)
        add_text: Texto para agregar debajo de la imagen (opcional)
    """
    
    # Verificar que el archivo existe
    if not os.path.exists(image_path):
        print(f"Error: No se encuentra el archivo {image_path}")
        return
    
    try:
        # Cargar la imagen
        img = Image.open(image_path)
        
        # Convertir a RGB si es necesario
        if img.mode != 'RGB':
            img = img.convert('RGB')
        
        # Obtener dimensiones originales
        orig_width, orig_height = img.size
        print(f"Imagen original: {orig_width}x{orig_height} píxeles")
        
        # Redimensionar si es muy grande
        if max(orig_width, orig_height) > max_size:
            ratio = max_size / max(orig_width, orig_height)
            new_width = int(orig_width * ratio)
            new_height = int(orig_height * ratio)
            img = img.resize((new_width, new_height), Image.Resampling.NEAREST)
            print(f"Imagen redimensionada a: {new_width}x{new_height} píxeles")
        
        # Convertir a array numpy
        img_array = np.array(img)
        height, width, channels = img_array.shape
        
        # Extraer canales RGB
        R = img_array[:, :, 0]
        G = img_array[:, :, 1]
        B = img_array[:, :, 2]
        
        # Generar código Octave
        octave_code = generate_octave_code(R, G, B, image_path, add_text)
        
        # Guardar o imprimir el código
        if output_file:
            with open(output_file, 'w', encoding='utf-8') as f:
                f.write(octave_code)
            print(f"\nCódigo Octave guardado en: {output_file}")
        else:
            print("\n" + "="*60)
            print("CÓDIGO OCTAVE GENERADO:")
            print("="*60)
            print(octave_code)
        
        return octave_code
        
    except Exception as e:
        print(f"Error al procesar la imagen: {e}")
        return None

def generate_octave_code(R, G, B, image_name, add_text=None):
    """
    Genera el código Octave a partir de las matrices RGB
    """
    
    height, width = R.shape
    
    # Iniciar el código
    code = []
    code.append("clc #Limpiar la ventana de comandos")
    code.append("clear all #Elimina todas las variables creadas")
    code.append("close all #Cierra todas las ventanas creadas")
    code.append("pkg load image; #Cargar paquete de imágenes")
    code.append("")
    code.append(f"# Imagen convertida desde: {os.path.basename(image_name)}")
    code.append(f"# Dimensiones: {height}x{width} píxeles")
    code.append("#" + "="*50)
    code.append("")
    
    # Generar matriz R
    code.append("# Matriz del canal ROJO")
    code.append("IM_R = [")
    for i in range(height):
        row_str = "    "
        for j in range(width):
            row_str += f"{R[i, j]:3d}"
            if j < width - 1:
                row_str += " "
        if i < height - 1:
            row_str += ";"
        code.append(row_str)
    code.append("];")
    code.append("")
    
    # Generar matriz G
    code.append("# Matriz del canal VERDE")
    code.append("IM_G = [")
    for i in range(height):
        row_str = "    "
        for j in range(width):
            row_str += f"{G[i, j]:3d}"
            if j < width - 1:
                row_str += " "
        if i < height - 1:
            row_str += ";"
        code.append(row_str)
    code.append("];")
    code.append("")
    
    # Generar matriz B
    code.append("# Matriz del canal AZUL")
    code.append("IM_B = [")
    for i in range(height):
        row_str = "    "
        for j in range(width):
            row_str += f"{B[i, j]:3d}"
            if j < width - 1:
                row_str += " "
        if i < height - 1:
            row_str += ";"
        code.append(row_str)
    code.append("];")
    code.append("")
    
    # Código para combinar y mostrar
    code.append("# Combinar las matrices RGB")
    code.append("I_RGB(:,:,1) = IM_R;")
    code.append("I_RGB(:,:,2) = IM_G;")
    code.append("I_RGB(:,:,3) = IM_B;")
    code.append("I_RGB = uint8(I_RGB);")
    code.append("")
    code.append("# Obtener dimensiones")
    code.append("[r c nm] = size(I_RGB);")
    code.append("printf('Dimensiones de la imagen: %d x %d x %d\\n', r, c, nm);")
    code.append("")
    
    # Agregar escalado si la imagen es pequeña
    if max(height, width) < 30:
        code.append("# Escalar la imagen para mejor visualización")
        code.append("scale_factor = 10;")
        code.append("I_RGB_scaled = imresize(I_RGB, scale_factor, 'nearest');")
        code.append("")
        code.append("# Mostrar imagen escalada")
        code.append("figure(1)")
        code.append("imshow(I_RGB_scaled);")
    else:
        code.append("# Mostrar la imagen")
        code.append("figure(1)")
        code.append("imshow(I_RGB);")
    
    code.append(f"title('Imagen RGB - {os.path.basename(image_name)}', 'fontsize', 14)")
    code.append("xlabel('Píxeles')")
    code.append("axis('on')")
    
    # Agregar texto si se especifica
    if add_text:
        if max(height, width) < 30:
            text_y = height * 10 + 20
            text_x = 10
        else:
            text_y = height + 10
            text_x = 10
        code.append(f"text({text_x}, {text_y}, '{add_text}', 'fontsize', 20, 'fontweight', 'bold')")
    
    code.append("")
    code.append("# Mostrar imagen original sin escalar")
    code.append("figure(2)")
    code.append("imshow(I_RGB);")
    code.append("title('Imagen Original', 'fontsize', 12)")
    code.append("xlabel(sprintf('Dimensiones: %d x %d píxeles', r, c))")
    code.append("axis('on')")
    
    return "\n".join(code)

def create_compact_version(image_path, output_file=None, max_size=20):
    """
    Crea una versión compacta del código (matrices más pequeñas)
    """
    
    if not os.path.exists(image_path):
        print(f"Error: No se encuentra el archivo {image_path}")
        return
    
    try:
        # Cargar y procesar la imagen
        img = Image.open(image_path)
        if img.mode != 'RGB':
            img = img.convert('RGB')
        
        # Forzar redimensionado a tamaño pequeño
        orig_width, orig_height = img.size
        ratio = max_size / max(orig_width, orig_height)
        new_width = int(orig_width * ratio)
        new_height = int(orig_height * ratio)
        img = img.resize((new_width, new_height), Image.Resampling.LANCZOS)
        
        # Convertir a array
        img_array = np.array(img)
        
        # Generar código compacto
        code = []
        code.append("clc; clear all; close all; pkg load image;")
        code.append("")
        code.append(f"# Imagen compacta: {new_height}x{new_width}")
        code.append("IM_R = [")
        
        # Formato compacto para R
        for row in img_array[:, :, 0]:
            code.append("  " + " ".join(f"{val:3d}" for val in row) + ";")
        code[-1] = code[-1][:-1] + "];"
        
        code.append("IM_G = [")
        for row in img_array[:, :, 1]:
            code.append("  " + " ".join(f"{val:3d}" for val in row) + ";")
        code[-1] = code[-1][:-1] + "];"
        
        code.append("IM_B = [")
        for row in img_array[:, :, 2]:
            code.append("  " + " ".join(f"{val:3d}" for val in row) + ";")
        code[-1] = code[-1][:-1] + "];"
        
        code.append("")
        code.append("I_RGB(:,:,1)=IM_R; I_RGB(:,:,2)=IM_G; I_RGB(:,:,3)=IM_B;")
        code.append("I_RGB=uint8(I_RGB);")
        code.append("figure; imshow(imresize(I_RGB,10,'nearest'));")
        code.append("title('Imagen Pixelada'); axis('on');")
        
        compact_code = "\n".join(code)
        
        if output_file:
            with open(output_file, 'w') as f:
                f.write(compact_code)
            print(f"Versión compacta guardada en: {output_file}")
        else:
            print("\nVERSIÓN COMPACTA:")
            print(compact_code)
        
        return compact_code
        
    except Exception as e:
        print(f"Error: {e}")
        return None

# Función principal
def main():
    print("="*60)
    print("CONVERTIDOR DE IMAGEN A CÓDIGO OCTAVE")
    print("="*60)
    
    if len(sys.argv) > 1:
        # Usar argumentos de línea de comandos
        image_path = sys.argv[1]
        output_file = sys.argv[2] if len(sys.argv) > 2 else None
    else:
        # Modo interactivo
        image_path = input("Ingresa la ruta de la imagen: ").strip()
        
        save_option = input("¿Guardar el código en un archivo? (s/n): ").strip().lower()
        if save_option == 's':
            output_file = input("Nombre del archivo de salida (.m): ").strip()
            if not output_file.endswith('.m'):
                output_file += '.m'
        else:
            output_file = None
        
        add_text = input("Texto para agregar debajo de la imagen (Enter para omitir): ").strip()
        if not add_text:
            add_text = None
        
        max_size = input("Tamaño máximo en píxeles (Enter para 50): ").strip()
        max_size = int(max_size) if max_size else 50
        
        compact = input("¿Generar versión compacta adicional? (s/n): ").strip().lower()
        
        # Generar código normal
        image_to_octave_code(image_path, output_file, max_size, add_text)
        
        # Generar versión compacta si se solicita
        if compact == 's':
            compact_file = output_file.replace('.m', '_compact.m') if output_file else None
            print("\n" + "="*60)
            create_compact_version(image_path, compact_file, 20)

if __name__ == "__main__":
    main()