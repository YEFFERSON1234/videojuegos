# logica/base_logica.py

class BaseLogica:
    
    def __init__(self, x, y):
        self.x = float(x)
        self.y = float(y)
        self.vx = 0.0  
        self.vy = 0.0  
        self.en_suelo = False  

    # --- SETTERS BÁSICOS ---
    def setX(self, x):
        self.x = float(x)

    def setY(self, y):
        self.y = float(y)

    def setXY(self, x, y):
        self.x = float(x)
        self.y = float(y)

    def setVx(self, vx):
        self.vx = float(vx)

    def setVy(self, vy):
        self.vy = float(vy)

    def setEnSuelo(self, estado):
        self.en_suelo = estado

    # --- GETTERS ---
    def getX(self):
        return self.x

    def getY(self):
        return self.y

    def getXY(self):
        return (self.x, self.y)

    def getVx(self):
        return self.vx

    def getVy(self):
        return self.vy

    def isEnSuelo(self):
        return self.en_suelo

    def moverIzquierda(self, velocidad):
        self.vx = -float(velocidad)

    def moverDerecha(self, velocidad):
        self.vx = float(velocidad)
        
    def detenerX(self):
        self.vx = 0.0

    def saltar(self, fuerza_salto):
        if self.en_suelo:
            self.vy = -float(fuerza_salto)
            self.en_suelo = False