from entidades.entidad import Entidad
from logica.estado_entidad import EstadoEntidad
from grafica.sprites_generador import crear_animaciones_enemigo

_PLANTILLAS = {
    "Goblin":   (30, 40, (90, 150, 70),  40, 40, 3.0, 8.0,  0.9),
    "Mutante":  (38, 52, (120, 90, 140), 80, 60, 2.0, 16.0, 1.1),
    "Cultista": (34, 48, (60, 50, 55),   35, 70, 1.6, 12.0, 1.4),
}

class Enemigo(Entidad):

    def __init__(self, x, y, tipo="Goblin"):
        ancho, alto, color, hp, estamina, velocidad, dano, cadencia = _PLANTILLAS.get(
            tipo, _PLANTILLAS["Goblin"])

        super().__init__(x, y, ancho, alto, color, f"Enemigo_{tipo}", hp, estamina, velocidad, dano, cadencia)

        self.animaciones = crear_animaciones_enemigo(tipo)
        self.tipo = tipo

        self.rango_vision = 280
        self.rango_ataque = 40
        self.direccion_patrulla = 1
        
        self.quiere_saltar = False

    def update_ia(self, tito):
        """Comportamiento del enemigo en tiempo real."""
        if not self.stats.estaVivo() or not self.estado.puede_moverse():
            self.logica.detenerX()
            return

        dist_x = tito.logica.getX() - self.logica.getX()
        dist_y = tito.logica.getY() - self.logica.getY() 

        if abs(dist_y) < 140 and abs(dist_x) <= self.rango_vision:
            
            if dist_y < -20:
                self.quiere_saltar = True
                if self.logica.isEnSuelo() and self.estado.puede_moverse():
                    self.logica.saltar(16.0) # Fuerza de salto
                    self.estado.cambiar_estado(EstadoEntidad.SALTANDO)
            else:
                self.quiere_saltar = False
            if dist_x > self.rango_ataque:
                self.logica.moverDerecha(self.stats.getVelocidad())
            elif dist_x < -self.rango_ataque:
                self.logica.moverIzquierda(self.stats.getVelocidad())
            else:
               
                self.logica.detenerX()
                if self.tiempo_ultimo_ataque >= self.stats.getCadenciaAtaque():
                    self.estado.cambiar_estado(EstadoEntidad.ATACANDO)
                    self.tiempo_ultimo_ataque = 0.0
                    tito.recibir_dano(self.stats.getDanoAtaque())
        else:
            self.quiere_saltar = False
            vel = self.stats.getVelocidad() * 0.6
            if self.direccion_patrulla == 1:
                self.logica.moverDerecha(vel)
            else:
                self.logica.moverIzquierda(vel)

    def invertir_patrulla(self):
      
        self.direccion_patrulla *= -1