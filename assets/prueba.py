import pygame
import sys
from motor.svg_loader import SVGLoader
from motor.svg_renderer import SVGRenderer
from motor.pygame_renderer import PygameRenderer

# 1. Inicializar Pygame
pygame.init()
pantalla = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Prueba de Motor SVG")
reloj = pygame.time.Clock()

# 2. Cargar y procesar el SVG
print("Cargando y procesando SVG...")
svg = SVGLoader("assets/personajes/orco.svg")
flatten_renderer = SVGRenderer(resolucion=5)

# Guardaremos todos los polígonos ya procesados en una lista para dibujarlos rápido
todos_los_poligonos = []
for path in svg.get_paths():
    poligonos = flatten_renderer.flatten_path(path)
    todos_los_poligonos.extend(poligonos)

# 3. Preparar el pintor de Pygame
pintor = PygameRenderer(color_por_defecto=(0, 255, 0), grosor_linea=2) # Un lindo verde orco

print("¡Todo listo! Abriendo ventana...")

# 4. Bucle principal
corriendo = True
while corriendo:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            corriendo = False

    # Limpiar pantalla (negro)
    pantalla.fill((0, 0, 0))

    # ¡DIBUJAR! 
    # Le pasamos la pantalla, los polígonos.
    # El orco parece enorme según tus logs (coordenadas de 1900!), así que 
    # usaremos una escala muy pequeñita (ej. 0.2) y lo moveremos un poco al centro.
    pintor.draw_svg(
        pantalla, 
        todos_los_poligonos, 
        offset_x=100, 
        offset_y=100, 
        escala=0.2 
    )

    pygame.display.flip()
    reloj.tick(60)

pygame.quit()
sys.exit()