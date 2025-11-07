clc #Limpiar la ventana de comandos
clear all #Elimina todas las variables creadas
close all #Cierra todas las ventanas creadas
pkg load image; #Cargar paquete de imágenes

# Imagen convertida desde: tarea.png
# Dimensiones: 15x10 píxeles
#==================================================

# Matriz del canal ROJO
IM_R = [
      0   0   0   0   0   0   0   0   0   0;
      0   0   0   0   0 240   0   0   0   0;
      0   0   0 240 180   0   0   0   0   0;
      0   0   8 180 240   8   0   0   0   0;
      0   0   8 180  29 210   0   0   0   0;
      0   0  29 210 236   8   0   0 164   0;
      0   0  29  58 236 183   0   8 164   0;
      0   0   0   0 135   8  29 210   0   0;
      0   0  30 236   0  72   0   0   0   0;
      0   0   0  49 236 236   8   0   0   0;
      0   0   0  29   0   0  49   0   0   0;
      0   0  42 240   0   8 240   8   0   0;
      0   0  62   8   0  42   8   0   0   0;
      0   0   0   8   0   0   8   0   0   0;
      0   0   0   0   0   0   0   0   0   0
];

# Matriz del canal VERDE
IM_G = [
      0   0   0   0   0   0   0   0   0   0;
      0   0   0   0   0 240   0   0   0   0;
      0   0   0 240 180   0   0   0   0   0;
      0   0   8 180 240   8   0   0   0   0;
      0   0   8 180  58 110   0   0   0   0;
      0   0  45 110 170   8   0   0  68   0;
      0   0  45  73 170 161   0   8  68   0;
      0   0   0   0 105   8  45 110   0   0;
      0   0  24 170   0  56   0   0   0   0;
      0   0   0  82 170 170   8   0   0   0;
      0   0   0  58   0   0  82   0   0   0;
      0   0  30 240   0   8 240   8   0   0;
      0   0  39   8   0  30   8   0   0   0;
      0   0   0   8   0   0   8   0   0   0;
      0   0   0   0   0   0   0   0   0   0
];

# Matriz del canal AZUL
IM_B = [
      0   0   0   0   0   0   0   0   0   0;
      0   0   0   0   0 248   0   0   0   0;
      0   0   0 248 186   0   0   0   0   0;
      0   0   8 186 248   8   0   0   0   0;
      0   0   8 186 138  74   0   0   0   0;
      0   0  68  74 110   8   0   0  27   0;
      0   0  68 106 110  73   0   8  27   0;
      0   0   0   0  40   8  68  74   0   0;
      0   0  24 110   0  56   0   0   0   0;
      0   0   0 177 110 110   8   0   0   0;
      0   0   0 138   0   0 177   0   0   0;
      0   0  16 248   0   8 248   8   0   0;
      0   0  23   8   0  16   8   0   0   0;
      0   0   0   8   0   0   8   0   0   0;
      0   0   0   0   0   0   0   0   0   0
];

# Combinar las matrices RGB
I_RGB(:,:,1) = IM_R;
I_RGB(:,:,2) = IM_G;
I_RGB(:,:,3) = IM_B;
I_RGB = uint8(I_RGB);

# Obtener dimensiones
[r c nm] = size(I_RGB);
printf('Dimensiones de la imagen: %d x %d x %d\n', r, c, nm);

# Escalar la imagen para mejor visualización
scale_factor = 10;
I_RGB_scaled = imresize(I_RGB, scale_factor, 'nearest');

# Mostrar imagen escalada
figure(1)
imshow(I_RGB_scaled);
title('Imagen RGB - tarea.png', 'fontsize', 14)
xlabel('Píxeles')
axis('on')

# Mostrar imagen original sin escalar
figure(2)
imshow(I_RGB);
title('Imagen Original', 'fontsize', 12)
xlabel(sprintf('Dimensiones: %d x %d píxeles', r, c))
axis('on')