# logica/caja_colision.py

class CajaColision:
    """
    Representa un rectángulo matemático puro para calcular colisiones.
    No depende de Pygame, ideal para portar el motor a OpenGL en el futuro.
    """
    def __init__(self, x, y, ancho, alto, offset_x=0, offset_y=0):
        self.ancho = float(ancho)
        self.alto = float(alto)
        self.offset_x = float(offset_x) # Por si la caja es más pequeña que el sprite
        self.offset_y = float(offset_y)
        
        # Posición real de la caja
        self.x = float(x) + self.offset_x
        self.y = float(y) + self.offset_y

    def actualizar_posicion(self, x_entidad, y_entidad):
        """Actualiza la caja basándose en la posición del personaje."""
        self.x = float(x_entidad) + self.offset_x
        self.y = float(y_entidad) + self.offset_y

    def colisiona_con(self, otra_caja):
        """
        Calcula matemáticamente si esta caja se superpone con otra.
        Retorna True si hay colisión, False si no.
        """
        if not isinstance(otra_caja, CajaColision):
            return False
            
        # Lógica matemática de colisión AABB
        if (self.x < otra_caja.x + otra_caja.ancho and
            self.x + self.ancho > otra_caja.x and
            self.y < otra_caja.y + otra_caja.alto and
            self.y + self.alto > otra_caja.y):
            return True
            
        return False