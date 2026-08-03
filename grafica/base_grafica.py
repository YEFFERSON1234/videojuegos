# grafica/base_grafica.py

class BaseGrafica:
    """
    Almacena el estado visual puro de una entidad en 2D.
    Guarda posición, dimensiones, color de respaldo, transparencia y dirección.
    """
    def __init__(self, x, y, ancho, alto):
        self.x = float(x)
        self.y = float(y)
        self.ancho = int(ancho)
        self.alto = int(alto)
        
        self.color = (255, 255, 255) # Color temporal si no hay sprites
        self.alfa = 255              # Opacidad (0 a 255)
        self.mirando_derecha = True  # Determina si el sprite debe voltearse

    # --- SETTERS ---
    def set_xy(self, x, y):
        self.x = float(x)
        self.y = float(y)

    def set_dimensiones(self, ancho, alto):
        self.ancho = int(ancho)
        self.alto = int(alto)

    def set_color(self, color):
        self.color = color

    def set_alfa(self, alfa):
        self.alfa = max(0, min(255, int(alfa)))

    def set_mirando_derecha(self, estado):
        self.mirando_derecha = bool(estado)

    # --- GETTERS ---
    def get_x(self): return self.x
    def get_y(self): return self.y
    def get_ancho(self): return self.ancho
    def get_alto(self): return self.alto
    def get_color(self): return self.color
    def get_alfa(self): return self.alfa
    def is_mirando_derecha(self): return self.mirando_derecha