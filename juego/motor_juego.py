import pygame
from entidades.tito import Tito
from entidades.enemigo import Enemigo
from logica.caja_colision import CajaColision
from logica.estado_entidad import EstadoEntidad
from juego.generador_mapa import GeneradorMapa 

class MotorJuego:
  
    def __init__(self, ancho_nivel, alto_nivel):
        self.ancho_nivel = ancho_nivel
        self.alto_nivel = alto_nivel
    
        self.gravedad = 0.6          
        self.vel_max_caida = 15.0    
        
        self.tito = None
        self.enemigos = []
        self.plataformas = []        
        
        self.nivel_actual = 1
        self.terminado = False
        self.ganador = False
        self.juego_completado = False 

    def inicializar_nivel(self):
        generador = GeneradorMapa(self.ancho_nivel, self.alto_nivel)
        datos_nivel = generador.obtener_nivel(self.nivel_actual)
        
        spawn_x, spawn_y = datos_nivel['spawn']
        self.tito = Tito(spawn_x, spawn_y)
        
        self.plataformas = []
        for plat in datos_nivel['plataformas']:
            nueva_caja = CajaColision(plat['x'], plat['y'], plat['ancho'], plat['alto'])
            self.plataformas.append(nueva_caja)

        self.enemigos = []
        if 'enemigos' in datos_nivel:
            for e in datos_nivel['enemigos']:
                self.enemigos.append(Enemigo(e['x'], e['y'], e['tipo']))

        meta_x, meta_y = datos_nivel['meta']
        self.meta = CajaColision(meta_x, 0, 40, self.alto_nivel)

        self.terminado = False
        self.ganador = False

    def update(self, delta_tiempo):
        """Actualiza el mundo de juego paso a paso."""
        if self.terminado:
            return

        self.tito.update(delta_tiempo, self.gravedad, self.vel_max_caida)
        self._resolver_colisiones_entidad(self.tito)

        if self.tito.atacando_ahora:
            hitbox_hacha = self.tito.hitbox_ataque
            for enemigo in self.enemigos:
                if enemigo.stats.estaVivo() and hitbox_hacha.colisiona_con(enemigo.get_hitbox()):
                    enemigo.recibir_dano(self.tito.stats.getDanoAtaque())
                    
                    fuerza_empuje = 15 if self.tito.grafica.is_mirando_derecha() else -15
                    enemigo.logica.setX(enemigo.logica.getX() + fuerza_empuje)
                    
            self.tito.atacando_ahora = False 

        enemigos_vivos = []
        for enemigo in self.enemigos:
            if enemigo.stats.estaVivo():
                enemigo.update_ia(self.tito)
 
                if hasattr(enemigo, 'quiere_saltar') and enemigo.quiere_saltar:
                    if enemigo.logica.isEnSuelo() and enemigo.estado.puede_moverse():
                        enemigo.logica.saltar(15.0) 
                        enemigo.estado.cambiar_estado(EstadoEntidad.SALTANDO)
                    enemigo.quiere_saltar = False 

                enemigo.update(delta_tiempo, self.gravedad, self.vel_max_caida)
                self._resolver_colisiones_entidad(enemigo)
                enemigos_vivos.append(enemigo)
            elif enemigo.estado.get_tiempo_estado() < 0.6:
                enemigo.update(delta_tiempo, self.gravedad, self.vel_max_caida)
                self._resolver_colisiones_entidad(enemigo)
                enemigos_vivos.append(enemigo)

        self.enemigos = enemigos_vivos
        if not self.tito.stats.estaVivo():
            self.terminado = True

        if self.tito.logica.getY() > self.alto_nivel + 100:
            self.terminado = True
            self.ganador = False 

        if not self.terminado and self.tito.get_hitbox().colisiona_con(self.meta):
            self.ganador = True
            self.terminado = True
            
            if self.nivel_actual == 5:
                self.juego_completado = True

    def _resolver_colisiones_entidad(self, entidad):
      
        hitbox = entidad.get_hitbox()
        entidad.logica.setEnSuelo(False)
        
        for plat in self.plataformas:
            if hitbox.colisiona_con(plat):
            
                if entidad.logica.getVy() > 0 and (hitbox.y + hitbox.alto - entidad.logica.getVy() <= plat.y + 15):
                    entidad.logica.setY(plat.y - hitbox.alto - hitbox.offset_y)
                    entidad.logica.setVy(0)
                    entidad.logica.setEnSuelo(True)
                    hitbox.actualizar_posicion(entidad.logica.getX(), entidad.logica.getY())
                    
                    if isinstance(entidad, Enemigo):
                    
                        if hitbox.x <= plat.x:
                            entidad.logica.setX(plat.x - hitbox.offset_x)
                            entidad.direccion_patrulla = 1  
                        
                        elif hitbox.x + hitbox.ancho >= plat.x + plat.ancho:
                            entidad.logica.setX(plat.x + plat.ancho - hitbox.ancho - hitbox.offset_x)
                            entidad.direccion_patrulla = -1 
                    
    def get_tito(self):
        return self.tito

    def get_enemigos(self):
        return self.enemigos
        
    def get_plataformas(self):
        return self.plataformas

    def get_meta(self):
        return self.meta

    def enemigos_restantes(self):
        return sum(1 for e in self.enemigos if e.stats.estaVivo())

    def get_nivel_actual(self):
        return self.nivel_actual

    def esta_terminado(self):
        return self.terminado

    def es_ganador(self):
        return self.ganador

    def es_juego_completado(self):
        return self.juego_completado