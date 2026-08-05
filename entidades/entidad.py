# entidades/entidad.py

from logica.base_logica import BaseLogica
from logica.base_stats import BaseStats
from logica.caja_colision import CajaColision
from logica.estado_entidad import EstadoEntidad
from grafica.base_grafica import BaseGrafica
from grafica.animacion import GestorAnimaciones

class Entidad:

    def __init__(self, x, y, ancho, alto, color, nombre, hp, estamina, velocidad, dano, cadencia):
        self.logica = BaseLogica(x, y)
        self.stats = BaseStats(hp, estamina, velocidad, dano, cadencia)
        self.estado = EstadoEntidad()
        self.hitbox = CajaColision(x, y, ancho, alto)
        self.grafica = BaseGrafica(x, y, ancho, alto)
        self.grafica.set_color(color) 
        self.animaciones = GestorAnimaciones()
        self.nombre = nombre
        self.tiempo_ultimo_ataque = 0.0

    def update(self, delta_tiempo, gravedad, vel_max_caida):
      
        if not self.logica.isEnSuelo():
            nueva_vy = self.logica.getVy() + gravedad
            if nueva_vy > vel_max_caida:
                nueva_vy = vel_max_caida
            self.logica.setVy(nueva_vy)

        nuevo_x = self.logica.getX() + self.logica.getVx()
        nuevo_y = self.logica.getY() + self.logica.getVy()
        self.logica.setXY(nuevo_x, nuevo_y)
        self.hitbox.actualizar_posicion(nuevo_x, nuevo_y)
        self.grafica.set_xy(nuevo_x, nuevo_y) 
        
        if self.logica.getVx() > 0:
            self.grafica.set_mirando_derecha(True)  
        elif self.logica.getVx() < 0:
            self.grafica.set_mirando_derecha(False)

        self._actualizar_estado_automatico()
        self.animaciones.cambiar_animacion(self.estado.get_estado())
        self.estado.actualizar_tiempo(delta_tiempo)
        self.animaciones.actualizar(delta_tiempo)
        self.tiempo_ultimo_ataque += delta_tiempo

    def _actualizar_estado_automatico(self):
        estado_actual = self.estado.get_estado()

        if estado_actual == EstadoEntidad.MUERTO:
            return

        if estado_actual == EstadoEntidad.ATACANDO:
            if self.estado.get_tiempo_estado() > 0.3:
                self.estado.cambiar_estado(EstadoEntidad.IDLE)
            return

        if estado_actual == EstadoEntidad.RECIBIENDO_DANO:
            if self.estado.get_tiempo_estado() > 0.25:
                self.estado.cambiar_estado(EstadoEntidad.IDLE)
            return

        if not self.logica.isEnSuelo():
            if self.logica.getVy() < 0:
                self.estado.cambiar_estado(EstadoEntidad.SALTANDO)
            else:
                self.estado.cambiar_estado(EstadoEntidad.CAYENDO)
        elif estado_actual in (EstadoEntidad.SALTANDO, EstadoEntidad.CAYENDO):
            if self.logica.getVx() != 0:
                self.estado.cambiar_estado(EstadoEntidad.CORRIENDO)
            else:
                self.estado.cambiar_estado(EstadoEntidad.IDLE)

    def recibir_dano(self, cantidad):
        self.stats.recibirDanio(cantidad)
        if not self.stats.estaVivo():
            self.estado.cambiar_estado(EstadoEntidad.MUERTO)
        else:
            self.estado.cambiar_estado(EstadoEntidad.RECIBIENDO_DANO)
            
    def get_hitbox(self):
        return self.hitbox

    def get_grafica(self):
        return self.grafica