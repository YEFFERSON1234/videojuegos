# main.py

import pygame
import sys
from escena.escena_principal import EscenaPrincipal

# Inicialización de Pygame
pygame.init()

# Pantalla completa adaptada a tu monitor
pantalla = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
pygame.display.set_caption("Tito's Descent: Ogre's Domain (Acción 2D)")
clock = pygame.time.Clock()

# --- PANTALLA DE CARGA ---
pantalla.fill((20, 20, 25))
fuente_carga = pygame.font.SysFont('arial', 50, bold=True)
texto_carga = fuente_carga.render("CARGANDO MAZMORRA...", True, (255, 255, 255))
rect_carga = texto_carga.get_rect(center=(pantalla.get_width()//2, pantalla.get_height()//2))
pantalla.blit(texto_carga, rect_carga)
pygame.display.flip() # Mostramos el texto en pantalla
# -------------------------

# Crear la escena principal
escena = EscenaPrincipal()

# Bucle principal del juego
while True:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        # Salir del modo pantalla completa presionando la tecla ESC
        if evento.type == pygame.KEYDOWN and evento.key == pygame.K_ESCAPE:
            pygame.quit()
            sys.exit()

        # Pasar el evento a la escena para procesar inputs de una sola pulsación
        escena.input(evento)

    # Actualizar la lógica del juego y físicas
    escena.update()

    # Limpiar pantalla
    pantalla.fill((0, 0, 0))

    # Renderizar todo (Cámara, Fondos, Plataformas y Entidades)
    escena.render(pantalla)

    # Actualizar display
    pygame.display.flip()

    # Controlar FPS a 60 (Vital para la estabilidad de la gravedad)
    clock.tick(60)