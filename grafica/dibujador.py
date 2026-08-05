import pygame
import math
from grafica.generador_fondos import GeneradorFondos

class DibujadorEscena:

    def __init__(self, ancho_pantalla, alto_pantalla):
        self.ancho_pantalla = ancho_pantalla
        self.alto_pantalla = alto_pantalla
        self.camara_x = 0.0
        self.camara_y = 0.0
        self.color_cielo_fallback = (30, 25, 45)       
        self.creador_fondos = GeneradorFondos(ancho_pantalla, alto_pantalla)
        self.imagen_fondo = None
        self.imagen_parallax = None

    def cargar_tema_nivel(self, tema):
        self.imagen_fondo, self.imagen_parallax = self.creador_fondos.generar(tema)

    def actualizar_camara(self, objetivo_x, objetivo_y):
        self.camara_x = objetivo_x - (self.ancho_pantalla / 2)
        margen_y = self.alto_pantalla / 3
        if objetivo_y < self.camara_y + margen_y:
            self.camara_y = objetivo_y - margen_y
        elif objetivo_y > self.camara_y + self.alto_pantalla - margen_y:
            self.camara_y = objetivo_y - (self.alto_pantalla - margen_y)

    def renderizar_fondo(self, pantalla):
        if self.imagen_fondo:
            parallax_cielo = -(self.camara_x * 0.05) % self.ancho_pantalla
            pantalla.blit(self.imagen_fondo, (parallax_cielo, 0))
            pantalla.blit(self.imagen_fondo, (parallax_cielo - self.ancho_pantalla, 0))
            if self.imagen_parallax:
                parallax_2 = -(self.camara_x * 0.2) % self.ancho_pantalla
                pantalla.blit(self.imagen_parallax, (parallax_2, 0))
                pantalla.blit(self.imagen_parallax, (parallax_2 - self.ancho_pantalla, 0))
        else:
            pantalla.fill(self.color_cielo_fallback)

    def renderizar_plataformas(self, pantalla, lista_cajas_colision):
        color_tierra = (60, 70, 80)
        color_borde = (100, 110, 120)
        
        for caja in lista_cajas_colision:
            dibujo_x = caja.x - self.camara_x
            dibujo_y = caja.y - self.camara_y
            
            if (-caja.ancho < dibujo_x < self.ancho_pantalla and 
                -caja.alto < dibujo_y < self.alto_pantalla):
                rect = pygame.Rect(dibujo_x, dibujo_y, caja.ancho, caja.alto)
                pygame.draw.rect(pantalla, color_tierra, rect)
                pygame.draw.rect(pantalla, color_borde, rect, 2)

    def renderizar_entidad(self, pantalla, base_grafica, gestor_animaciones=None):
        if not base_grafica: return
        dibujo_x = base_grafica.get_x() - self.camara_x
        dibujo_y = base_grafica.get_y() - self.camara_y

        if (dibujo_x > self.ancho_pantalla or dibujo_x + base_grafica.get_ancho() < 0 or
            dibujo_y > self.alto_pantalla or dibujo_y + base_grafica.get_alto() < 0):
            return

        imagen = gestor_animaciones.get_imagen_actual() if gestor_animaciones else None

        if imagen:
            if not base_grafica.is_mirando_derecha():
                imagen = pygame.transform.flip(imagen, True, False)
            pos_x = dibujo_x + base_grafica.get_ancho() / 2 - imagen.get_width() / 2
            pos_y = dibujo_y + base_grafica.get_alto() - imagen.get_height()
            pantalla.blit(imagen, (pos_x, pos_y))
        else:
            rect = pygame.Rect(dibujo_x, dibujo_y, base_grafica.get_ancho(), base_grafica.get_alto())
            pygame.draw.rect(pantalla, base_grafica.get_color(), rect)

    def renderizar_meta(self, pantalla, caja_meta):
        x = caja_meta.x - self.camara_x
        y = caja_meta.y - self.camara_y
        if x + caja_meta.ancho < 0 or x > self.ancho_pantalla: return
        
        base_x = x + caja_meta.ancho / 2
        suelo_y = y + caja_meta.alto
        
        pygame.draw.rect(pantalla, (110, 90, 60), (base_x - 4, suelo_y - 220, 8, 220))
        t = pygame.time.get_ticks() / 250.0
        ondulacion = math.sin(t) * 6
        pygame.draw.polygon(pantalla, (200, 60, 60), [
            (base_x, suelo_y - 215), (base_x + 70 + ondulacion, suelo_y - 195), (base_x, suelo_y - 175)])
        
        radio = 26 + math.sin(t * 1.5) * 4
        aura = pygame.Surface((int(radio * 2), int(radio * 2)), pygame.SRCALPHA)
        pygame.draw.circle(aura, (255, 220, 100, 90), (int(radio), int(radio)), int(radio))
        pantalla.blit(aura, (base_x - radio, suelo_y - 40 - radio))
        pygame.draw.circle(pantalla, (255, 235, 150), (int(base_x), int(suelo_y - 40)), 10)