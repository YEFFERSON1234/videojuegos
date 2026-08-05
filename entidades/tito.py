# entidades/tito.py

from entidades.entidad import Entidad
from logica.estado_entidad import EstadoEntidad
from logica.caja_colision import CajaColision
from grafica.sprites_generador import crear_animaciones_tito

class Tito(Entidad):
   
    def __init__(self, x, y):
        super().__init__(x, y, 40, 60, (36, 50, 110), "Tito", 120, 100, 5.0, 25.0, 0.6)
        self.animaciones = crear_animaciones_tito()
        
        self.hitbox_ataque = CajaColision(0, 0, 50, 40) 
        self.atacando_ahora = False

    def intentar_moverse(self, direccion):
        if not self.estado.puede_moverse():
            return
            
        vel = self.stats.getVelocidad()
        if direccion == "IZQUIERDA":
            self.logica.moverIzquierda(vel)
            self.estado.cambiar_estado(EstadoEntidad.CORRIENDO)
        elif direccion == "DERECHA":
            self.logica.moverDerecha(vel)
            self.estado.cambiar_estado(EstadoEntidad.CORRIENDO)
        elif direccion == "QUIETO":
            self.logica.detenerX()
            self.estado.cambiar_estado(EstadoEntidad.IDLE)
        else:
            self.logica.detenerX()
            self.estado.cambiar_estado(EstadoEntidad.IDLE)

    def intentar_saltar(self):
        if self.estado.puede_moverse() and self.logica.isEnSuelo():
            self.logica.saltar(18.0) 
            self.estado.cambiar_estado(EstadoEntidad.SALTANDO)

    def intentar_atacar(self):
      
        if self.tiempo_ultimo_ataque >= self.stats.getCadenciaAtaque():
            self.estado.cambiar_estado(EstadoEntidad.ATACANDO)
            self.tiempo_ultimo_ataque = 0.0
            self.atacando_ahora = True
            self.logica.detenerX() 
            px, py = self.logica.getXY()
            if self.grafica.is_mirando_derecha():
                self.hitbox_ataque.actualizar_posicion(px + self.grafica.get_ancho(), py + 10)
            else:
                self.hitbox_ataque.actualizar_posicion(px - 50, py + 10)

    def update(self, delta_tiempo, gravedad, vel_max_caida):
        estaba_atacando = self.estado.get_estado() == EstadoEntidad.ATACANDO
        super().update(delta_tiempo, gravedad, vel_max_caida)

        if estaba_atacando and self.estado.get_estado() != EstadoEntidad.ATACANDO:
            self.atacando_ahora = False