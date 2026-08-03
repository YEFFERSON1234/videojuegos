# grafica/dibujador.py
import pygame

class DibujadorEscena:
    """
    Motor de renderizado para el juego de acción lateral 2D.
    Maneja la cámara, los fondos con efecto parallax y dibuja a las entidades usando sus animaciones.
    """
    def __init__(self, ancho_pantalla, alto_pantalla):
        self.ancho_pantalla = ancho_pantalla
        self.alto_pantalla = alto_pantalla
        
        # Cámara (coordenada superior izquierda del mundo que estamos viendo)
        self.camara_x = 0.0
        self.camara_y = 0.0
        
        self.imagen_fondo = None
        self.color_cielo = (30, 25, 45) # Color nocturno/fantasía oscura por defecto

    def set_fondo(self, ruta_imagen):
        """Carga una imagen de fondo y la ajusta a la pantalla."""
        try:
            img = pygame.image.load(ruta_imagen).convert()
            self.imagen_fondo = pygame.transform.scale(img, (self.ancho_pantalla, self.alto_pantalla))
        except Exception as e:
            print(f"Advertencia: No se pudo cargar el fondo {ruta_imagen}. {e}")

    def actualizar_camara(self, objetivo_x, objetivo_y):
        """Centra la cámara en las coordenadas dadas (usualmente las de Tito)."""
        # Centrado horizontal rígido
        self.camara_x = objetivo_x - (self.ancho_pantalla / 2)
        
        # Centrado vertical con margen (para no marear al saltar)
        margen_y = self.alto_pantalla / 3
        if objetivo_y < self.camara_y + margen_y:
            self.camara_y = objetivo_y - margen_y
        elif objetivo_y > self.camara_y + self.alto_pantalla - margen_y:
            self.camara_y = objetivo_y - (self.alto_pantalla - margen_y)

    def renderizar_fondo(self, pantalla):
        """Dibuja el fondo aplicando Parallax (movimiento lento para dar profundidad)."""
        if self.imagen_fondo:
            # Velocidad de parallax (0.2 significa que el fondo se mueve al 20% de la velocidad de la cámara)
            parallax_x = -(self.camara_x * 0.2) % self.ancho_pantalla
            
            # Dibujar imagen doble para hacer el efecto de bucle infinito
            pantalla.blit(self.imagen_fondo, (parallax_x, 0))
            pantalla.blit(self.imagen_fondo, (parallax_x - self.ancho_pantalla, 0))
        else:
            pantalla.fill(self.color_cielo)

    def renderizar_plataformas(self, pantalla, lista_cajas_colision):
        """Dibuja el terreno estático (por ahora rectángulos puros, luego serán texturas de IA)."""
        color_tierra = (60, 70, 80)
        color_borde = (100, 110, 120)
        
        for caja in lista_cajas_colision:
            dibujo_x = caja.x - self.camara_x
            dibujo_y = caja.y - self.camara_y
            
            # Optimización (Culling): Solo dibujar si está en pantalla
            if (-caja.ancho < dibujo_x < self.ancho_pantalla and 
                -caja.alto < dibujo_y < self.alto_pantalla):
                
                rect = pygame.Rect(dibujo_x, dibujo_y, caja.ancho, caja.alto)
                pygame.draw.rect(pantalla, color_tierra, rect)
                pygame.draw.rect(pantalla, color_borde, rect, 2) # Borde

    def renderizar_entidad(self, pantalla, base_grafica, gestor_animaciones=None):
        """
        Dibuja a un personaje. Intenta usar su animación actual; si no tiene, usa un rectángulo de color.
        """
        if not base_grafica:
            return

        dibujo_x = base_grafica.get_x() - self.camara_x
        dibujo_y = base_grafica.get_y() - self.camara_y

        # Optimización (Culling): No dibujar si está fuera de la cámara
        if (dibujo_x > self.ancho_pantalla or dibujo_x + base_grafica.get_ancho() < 0 or
            dibujo_y > self.alto_pantalla or dibujo_y + base_grafica.get_alto() < 0):
            return

        imagen_a_dibujar = None
        if gestor_animaciones:
            imagen_a_dibujar = gestor_animaciones.get_imagen_actual()

        if imagen_a_dibujar:
            # Si el personaje está mirando a la izquierda, volteamos el sprite en espejo
            if not base_grafica.is_mirando_derecha():
                imagen_a_dibujar = pygame.transform.flip(imagen_a_dibujar, True, False)
            
            # Dibujar sprite
            pantalla.blit(imagen_a_dibujar, (dibujo_x, dibujo_y))
        else:
            # Fallback: Modo prototipo (Rectángulo sólido si no hay sprites)
            rect = pygame.Rect(dibujo_x, dibujo_y, base_grafica.get_ancho(), base_grafica.get_alto())
            pygame.draw.rect(pantalla, base_grafica.get_color(), rect)