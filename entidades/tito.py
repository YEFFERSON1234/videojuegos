# entidades/tito.py

from entidades.entidad import Entidad
from logica.estado_entidad import EstadoEntidad
from logica.caja_colision import CajaColision

class Tito(Entidad):
    """
    El protagonista guerrero-ogro.
    Combate cuerpo a cuerpo con hacha y mecánicas de plataformas.
    """
    def __init__(self, x, y):
        # x, y, ancho(40), alto(60), color(azul-ogro), nombre, hp(120), est(100), vel(5), dano(25), cadencia(0.6)
        super().__init__(x, y, 40, 60, (36, 50, 110), "Tito", 120, 100, 5.0, 25.0, 0.6)
        
        # Hitbox del hacha (se activa solo al atacar)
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
        else:
            self.logica.detenerX()
            self.estado.cambiar_estado(EstadoEntidad.IDLE)

    def intentar_saltar(self):
        if self.estado.puede_moverse() and self.logica.isEnSuelo():
            self.logica.saltar(12.0) # Fuerza de salto
            self.estado.cambiar_estado(EstadoEntidad.SALTANDO)

    def intentar_atacar(self):
        """Ejecuta un hachazo si la cadencia lo permite."""
        if self.tiempo_ultimo_ataque >= self.stats.getCadenciaAtaque():
            self.estado.cambiar_estado(EstadoEntidad.ATACANDO)
            self.tiempo_ultimo_ataque = 0.0
            self.atacando_ahora = True
            self.logica.detenerX() # Se detiene para dar el hachazo
            
            # Posicionar la hitbox del hacha frente a Tito
            px, py = self.logica.getXY()
            
            # CORREGIDO: Usamos los métodos con guiones bajos que tiene tu BaseGrafica
            if self.grafica.is_mirando_derecha():
                self.hitbox_ataque.actualizar_posicion(px + self.grafica.get_ancho(), py + 10)
            else:
                self.hitbox_ataque.actualizar_posicion(px - 50, py + 10)

    def update(self, delta_tiempo, gravedad, vel_max_caida):
        super().update(delta_tiempo, gravedad, vel_max_caida)
        
        # Lógica para terminar el ataque después de un tiempo breve (ej: 0.3 seg)
        if self.estado.get_estado() == EstadoEntidad.ATACANDO:
            if self.estado.get_tiempo_estado() > 0.3:
                self.atacando_ahora = False
                self.estado.cambiar_estado(EstadoEntidad.IDLE)