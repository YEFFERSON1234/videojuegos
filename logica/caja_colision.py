# logica/caja_colision.py

class CajaColision:

    def __init__(self, x, y, ancho, alto, offset_x=0, offset_y=0):
        self.ancho = float(ancho)
        self.alto = float(alto)
        self.offset_x = float(offset_x) 
        self.offset_y = float(offset_y)
        self.x = float(x) + self.offset_x
        self.y = float(y) + self.offset_y

    def actualizar_posicion(self, x_entidad, y_entidad):
        self.x = float(x_entidad) + self.offset_x
        self.y = float(y_entidad) + self.offset_y

    def colisiona_con(self, otra_caja):

        if not isinstance(otra_caja, CajaColision):
            return False
        if (self.x < otra_caja.x + otra_caja.ancho and
            self.x + self.ancho > otra_caja.x and
            self.y < otra_caja.y + otra_caja.alto and
            self.y + self.alto > otra_caja.y):
            return True
            
        return False