# logica/base_stats.py

class BaseStats:
    def __init__(self, hp, estamina, velocidad, dano_ataque=10, cadencia_ataque=0.5):
        self.hp_max = float(hp)
        self.hp = float(hp)
        self.estamina_max = float(estamina)
        self.estamina = float(estamina)
        self.velocidad = float(velocidad)  
        self.dano_ataque = float(dano_ataque) 
        self.cadencia_ataque = float(cadencia_ataque) 

    def recibirDanio(self, cantidad):
        self.hp = max(0.0, self.hp - cantidad)
        
    def curar(self, cantidad):
        self.hp = min(self.hp_max, self.hp + cantidad)

    def consumirEstamina(self, cantidad):
        if self.estamina >= cantidad:
            self.estamina -= cantidad
            return True
        return False
        
    def recuperarEstamina(self, cantidad):
        self.estamina = min(self.estamina_max, self.estamina + cantidad)

    def estaVivo(self):
        return self.hp > 0

    def getHP(self):
        return self.hp

    def getHPMax(self):
        return self.hp_max

    def getEstamina(self):
        return self.estamina

    def getEstaminaMax(self):
        return self.estamina_max

    def getVelocidad(self):
        return self.velocidad
        
    def getDanoAtaque(self):
        return self.dano_ataque
        
    def getCadenciaAtaque(self):
        return self.cadencia_ataque