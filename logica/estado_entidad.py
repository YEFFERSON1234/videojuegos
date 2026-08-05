# logica/estado_entidad.py

class EstadoEntidad:
    IDLE = "IDLE"           # Quieto
    CORRIENDO = "CORRIENDO" # Moviéndose
    SALTANDO = "SALTANDO"   # En el aire subiendo
    CAYENDO = "CAYENDO"     # En el aire bajando
    ATACANDO = "ATACANDO"   # Dando un hachazo
    RECIBIENDO_DANO = "HURT" # Aturdido por un golpe
    MUERTO = "MUERTO"       # HP = 0
    
    def __init__(self):
        self.estado_actual = self.IDLE
        self.tiempo_en_estado = 0.0 

    def cambiar_estado(self, nuevo_estado):
        if self.estado_actual != nuevo_estado:
            self.estado_actual = nuevo_estado
            self.tiempo_en_estado = 0.0

    def actualizar_tiempo(self, delta_tiempo):
        self.tiempo_en_estado += delta_tiempo

    def get_estado(self):
        return self.estado_actual
        
    def get_tiempo_estado(self):
        return self.tiempo_en_estado
        
    def puede_moverse(self):
        estados_bloqueantes = [self.ATACANDO, self.RECIBIENDO_DANO, self.MUERTO]
        return self.estado_actual not in estados_bloqueantes