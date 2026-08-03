# entidades/enemigo.py

from entidades.entidad import Entidad
from logica.estado_entidad import EstadoEntidad

class Enemigo(Entidad):
    """
    Enemigo genérico para acción 2D. 
    Patrulla plataformas y persigue al jugador.
    """
    def __init__(self, x, y, tipo="Goblin"):
        # x, y, ancho(30), alto(40), color(rojo), nombre, hp(50), est(50), vel(2.5), dano(10), cadencia(1.0)
        super().__init__(x, y, 30, 40, (200, 50, 50), f"Enemigo_{tipo}", 50, 50, 2.5, 10.0, 1.0)
        self.rango_vision = 250
        self.rango_ataque = 40
        self.direccion_patrulla = 1 # 1 derecha, -1 izquierda

    def update_ia(self, tito):
        """Comportamiento del enemigo en tiempo real."""
        if not self.stats.estaVivo() or not self.estado.puede_moverse():
            self.logica.detenerX()
            return

        dist_x = tito.logica.getX() - self.logica.getX()
        dist_y = abs(tito.logica.getY() - self.logica.getY())

        # Si están más o menos en la misma altura y cerca
        if dist_y < 60 and abs(dist_x) <= self.rango_vision:
            # Perseguir
            if dist_x > self.rango_ataque:
                self.logica.moverDerecha(self.stats.getVelocidad())
            elif dist_x < -self.rango_ataque:
                self.logica.moverIzquierda(self.stats.getVelocidad())
            else:
                # Está en rango, atacar
                self.logica.detenerX()
                if self.tiempo_ultimo_ataque >= self.stats.getCadenciaAtaque():
                    self.estado.cambiar_estado(EstadoEntidad.ATACANDO)
                    self.tiempo_ultimo_ataque = 0.0
                    tito.recibir_dano(self.stats.getDanoAtaque())
        else:
            # Patrullar
            vel = self.stats.getVelocidad() * 0.5 # Camina más lento patrullando
            if self.direccion_patrulla == 1:
                self.logica.moverDerecha(vel)
            else:
                self.logica.moverIzquierda(vel)

    def invertir_patrulla(self):
        """Se llama desde el motor si el enemigo choca contra una pared o va a caerse."""
        self.direccion_patrulla *= -1