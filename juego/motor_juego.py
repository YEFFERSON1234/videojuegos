# juego/motor_juego.py

import pygame
from entidades.tito import Tito
from entidades.enemigo import Enemigo
from logica.caja_colision import CajaColision
from logica.estado_entidad import EstadoEntidad

class MotorJuego:
    """
    Orquesta la lógica central en TIEMPO REAL (Hack & Slash 2D).
    Maneja las físicas (gravedad), colisiones AABB, y el ciclo de vida de entidades.
    """
    def __init__(self, ancho_nivel, alto_nivel):
        self.ancho_nivel = ancho_nivel
        self.alto_nivel = alto_nivel
        
        # --- FÍSICAS DEL MUNDO ---
        self.gravedad = 0.6          # Fuerza que empuja hacia abajo cada frame
        self.vel_max_caida = 15.0    # Velocidad terminal para no caer infinitamente rápido
        
        # --- ENTIDADES ---
        self.tito = None
        self.enemigos = []
        self.plataformas = []        # Cajas de colisión estáticas (suelos, muros)
        
        # --- ESTADO DEL JUEGO ---
        self.nivel_actual = 1
        self.terminado = False
        self.ganador = False

    def inicializar_nivel(self):
        """Genera el escenario de plataformas y coloca a las entidades."""
        # 1. Crear a Tito (Aparece en las coordenadas X=100, Y=alto-150)
        self.tito = Tito(100, self.alto_nivel - 150)
        
        # 2. Crear las Plataformas (Terreno estático con CajaColision)
        # Parámetros: (x, y, ancho, alto)
        self.plataformas = [
            # Suelo principal a lo largo de todo el nivel
            CajaColision(0, self.alto_nivel - 50, self.ancho_nivel, 50),
            
            # Plataformas flotantes (Ejemplo)
            CajaColision(300, self.alto_nivel - 180, 200, 20),
            CajaColision(650, self.alto_nivel - 280, 250, 20),
            CajaColision(1000, self.alto_nivel - 150, 150, 20)
        ]
        
        # 3. Crear Enemigos
        self.enemigos = [
            Enemigo(400, self.alto_nivel - 150, "Goblin"),
            Enemigo(750, self.alto_nivel - 350, "Mutante"),
            Enemigo(1100, self.alto_nivel - 150, "Cultista")
        ]
        
        self.terminado = False
        self.ganador = False

    def update(self, delta_tiempo):
        """
        Actualiza el mundo de juego paso a paso en TIEMPO REAL.
        Delta_tiempo se usa para la duración de animaciones, pero las físicas se
        actualizan por frame para mayor responsividad.
        """
        if self.terminado:
            return

        # 1. ACTUALIZAR A TITO (Físicas e intenciones)
        self.tito.update(delta_tiempo, self.gravedad, self.vel_max_caida)
        self._resolver_colisiones_entidad(self.tito)
        
        # 2. COMBATE: Verificar si Tito ataca a un enemigo
        if self.tito.atacando_ahora:
            hitbox_hacha = self.tito.hitbox_ataque
            for enemigo in self.enemigos:
                if enemigo.stats.estaVivo() and hitbox_hacha.colisiona_con(enemigo.get_hitbox()):
                    # Aplicar daño
                    enemigo.recibir_dano(self.tito.stats.getDanoAtaque())
                    
                    # Pequeño empuje (Knockback) al enemigo
                    fuerza_empuje = 15 if self.tito.grafica.is_mirando_derecha() else -15
                    enemigo.logica.setX(enemigo.logica.getX() + fuerza_empuje)
                    
            # Evitamos que el hacha golpee 60 veces en un segundo apagando el flag de daño masivo
            self.tito.atacando_ahora = False 

        # 3. ACTUALIZAR ENEMIGOS
        enemigos_vivos = []
        for enemigo in self.enemigos:
            if enemigo.stats.estaVivo():
                # IA de plataformas (Patrullar o perseguir)
                enemigo.update_ia(self.tito)
                
                # Físicas del enemigo
                enemigo.update(delta_tiempo, self.gravedad, self.vel_max_caida)
                self._resolver_colisiones_entidad(enemigo)
                
                enemigos_vivos.append(enemigo)
        
        # Limpiar cadáveres de la lista
        self.enemigos = enemigos_vivos
        
        # 4. CONDICIÓN DE DERROTA
        if not self.tito.stats.estaVivo():
            self.terminado = True
            
        # 5. CONDICIÓN DE VICTORIA (Ejemplo: Llegar al final del nivel X > 2000)
        # if self.tito.logica.getX() >= self.ancho_nivel - 100:
        #     self.ganador = True
        #     self.terminado = True

    def _resolver_colisiones_entidad(self, entidad):
        """
        Calcula las colisiones de la caja (Hitbox) de una entidad contra el entorno sólido.
        Evita que Tito o los monstruos atraviesen el suelo.
        """
        hitbox = entidad.get_hitbox()
        
        # Asumimos que está cayendo hasta que se demuestre lo contrario
        entidad.logica.setEnSuelo(False)
        
        for plat in self.plataformas:
            if hitbox.colisiona_con(plat):
                
                # COLISIÓN VERTICAL (Piso)
                # Si la entidad está cayendo (Vy > 0) y su parte inferior choca con la parte superior de la plataforma
                if entidad.logica.getVy() > 0 and (hitbox.y + hitbox.alto - entidad.logica.getVy() <= plat.y + 15):
                    entidad.logica.setY(plat.y - hitbox.alto - hitbox.offset_y)
                    entidad.logica.setVy(0)
                    entidad.logica.setEnSuelo(True)
                    
                    # Sincronizamos la hitbox con la nueva posición corregida
                    hitbox.actualizar_posicion(entidad.logica.getX(), entidad.logica.getY())
                    
                # (Aquí se podría añadir colisión lateral (Muros) o de techos en el futuro)

    # --- GETTERS PARA LA CAPA GRÁFICA ---
    def get_tito(self):
        return self.tito

    def get_enemigos(self):
        return self.enemigos
        
    def get_plataformas(self):
        return self.plataformas

    def get_nivel_actual(self):
        return self.nivel_actual

    def esta_terminado(self):
        return self.terminado

    def es_ganador(self):
        return self.ganador