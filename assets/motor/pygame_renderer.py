import pygame

class PygameRenderer:
    def __init__(self, color_por_defecto=(255, 255, 255), grosor_linea=2):
        self.color = color_por_defecto
        self.grosor = grosor_linea

    def draw_svg(self, pantalla, poligonos, offset_x=0, offset_y=0, escala=1.0):
        # Iteramos sobre todas las listas de puntos que sacamos del Flatten
        for poligono in poligonos:
            if len(poligono) < 2:
                continue
            
            # Aplicar posición (offset) y escala a los puntos
            puntos_transformados = []
            for punto in poligono:
                # OJO: Los SVG a veces son inmensos, la escala nos salvará de dibujar 
                # algo que se salga de la pantalla.
                x_final = (punto[0] * escala) + offset_x
                y_final = (punto[1] * escala) + offset_y
                puntos_transformados.append((x_final, y_final))

            # Dibujar la lista de puntos como líneas conectadas
            pygame.draw.lines(
                pantalla, 
                self.color, 
                False,  # False significa que no forzamos a cerrar la forma con una línea extra
                puntos_transformados, 
                self.grosor
            )