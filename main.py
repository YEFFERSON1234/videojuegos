# main.py

import pygame
import sys
from escena.escena_principal import EscenaPrincipal

pygame.init()
pantalla = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
pygame.display.set_caption("Tito's Descent: Ogre's Domain (Acción 2D)")
clock = pygame.time.Clock()

pantalla.fill((20, 20, 25))
fuente_carga = pygame.font.SysFont('arial', 50, bold=True)
texto_carga = fuente_carga.render("CARGANDO MAZMORRA...", True, (255, 255, 255))
rect_carga = texto_carga.get_rect(center=(pantalla.get_width()//2, pantalla.get_height()//2))
pantalla.blit(texto_carga, rect_carga)
pygame.display.flip() 
escena = EscenaPrincipal()

while True:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if evento.type == pygame.KEYDOWN and evento.key == pygame.K_ESCAPE:
            pygame.quit()
            sys.exit()

        escena.input(evento)
    escena.update()
    pantalla.fill((0, 0, 0))
    escena.render(pantalla)
    pygame.display.flip()
    clock.tick(60)