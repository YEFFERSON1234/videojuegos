# entidades/entidad.py

from logica.base_logica import BaseLogica
from logica.base_stats import BaseStats
from logica.caja_colision import CajaColision
from logica.estado_entidad import EstadoEntidad
from grafica.base_grafica import BaseGrafica
from grafica.animacion import GestorAnimaciones

class Entidad:
    """
    Clase padre de todo personaje en el Hack & Slash 2D.
    Unifica físicas, stats, colisiones, estados y representación gráfica.
    """
    def __init__(self, x, y, ancho, alto, color, nombre, hp, estamina, velocidad, dano, cadencia):
        # 1. Componentes Lógicos
        self.logica = BaseLogica(x, y)
        self.stats = BaseStats(hp, estamina, velocidad, dano, cadencia)
        self.estado = EstadoEntidad()
        
        # Hitbox principal (Cuerpo)
        self.hitbox = CajaColision(x, y, ancho, alto)
        
        # 2. Componentes Gráficos
        self.grafica = BaseGrafica(x, y, ancho, alto)
        self.grafica.set_color(color)  # <-- Corregido a set_color
        self.animaciones = GestorAnimaciones()
        
        self.nombre = nombre
        self.tiempo_ultimo_ataque = 0.0

    def update(self, delta_tiempo, gravedad, vel_max_caida):
        """Actualiza físicas, estados y sincroniza los gráficos en cada frame."""
        
        # 1. FÍSICAS (Gravedad)
        if not self.logica.isEnSuelo():
            nueva_vy = self.logica.getVy() + gravedad
            if nueva_vy > vel_max_caida:
                nueva_vy = vel_max_caida
            self.logica.setVy(nueva_vy)

        # 2. MOVER ENTIDAD (Calculando nueva posición en base a su velocidad)
        nuevo_x = self.logica.getX() + self.logica.getVx()
        nuevo_y = self.logica.getY() + self.logica.getVy()
        self.logica.setXY(nuevo_x, nuevo_y)
        
        # 3. Sincronizar Hitbox
        self.hitbox.actualizar_posicion(nuevo_x, nuevo_y)
        
        # 4. Sincronizar Gráficos (Posición y dirección)
        self.grafica.set_xy(nuevo_x, nuevo_y)  # <-- Corregido a set_xy
        
        if self.logica.getVx() > 0:
            self.grafica.set_mirando_derecha(True)  # <-- Corregido
        elif self.logica.getVx() < 0:
            self.grafica.set_mirando_derecha(False) # <-- Corregido
            
        # 5. Actualizar estado y animaciones
        self.estado.actualizar_tiempo(delta_tiempo)
        self.animaciones.actualizar(delta_tiempo)
        self.tiempo_ultimo_ataque += delta_tiempo

    # --- ENVOLTORIOS UTILES ---
    def recibir_dano(self, cantidad):
        self.stats.recibirDanio(cantidad)
        if not self.stats.estaVivo():
            self.estado.cambiar_estado(EstadoEntidad.MUERTO)
            
    def get_hitbox(self):
        return self.hitbox

    def get_grafica(self):
        return self.grafica