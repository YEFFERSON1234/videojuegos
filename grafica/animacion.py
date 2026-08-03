# grafica/animacion.py
import pygame

class Animacion:
    """
    Maneja la reproducción de un conjunto de fotogramas (sprites) a lo largo del tiempo.
    """
    def __init__(self, fotogramas, tiempo_por_fotograma, loop=True):
        self.fotogramas = fotogramas  # Lista de pygame.Surface
        self.tiempo_por_fotograma = float(tiempo_por_fotograma)
        self.loop = loop
        
        self.tiempo_acumulado = 0.0
        self.indice_actual = 0
        self.terminada = False

    def actualizar(self, delta_tiempo):
        """Avanza la animación según el tiempo transcurrido (delta_tiempo en segundos)."""
        if self.terminada or not self.fotogramas:
            return

        self.tiempo_acumulado += delta_tiempo
        
        if self.tiempo_acumulado >= self.tiempo_por_fotograma:
            # Avanzamos un fotograma y restamos el tiempo usado
            self.tiempo_acumulado -= self.tiempo_por_fotograma
            self.indice_actual += 1
            
            # Comprobar si llegamos al final de la animación
            if self.indice_actual >= len(self.fotogramas):
                if self.loop:
                    self.indice_actual = 0 # Volver a empezar (Ej: animación de correr)
                else:
                    self.indice_actual = len(self.fotogramas) - 1
                    self.terminada = True # Quedarse en el último frame (Ej: animación de muerte)

    def reiniciar(self):
        """Vuelve la animación al primer fotograma."""
        self.indice_actual = 0
        self.tiempo_acumulado = 0.0
        self.terminada = False

    def get_fotograma_actual(self):
        """Devuelve la imagen que debe dibujarse en este instante."""
        if not self.fotogramas:
            return None
        return self.fotogramas[self.indice_actual]


class GestorAnimaciones:
    """
    Almacena todas las animaciones de un personaje (IDLE, CORRIENDO, ATACANDO).
    Permite cambiar entre ellas de forma fluida.
    """
    def __init__(self):
        self.animaciones = {}
        self.animacion_actual = None
        self.nombre_actual = ""

    def agregar_animacion(self, nombre, animacion):
        self.animaciones[nombre] = animacion

    def cambiar_animacion(self, nombre):
        """Cambia la animación actual solo si es diferente a la que ya está sonando."""
        if nombre != self.nombre_actual and nombre in self.animaciones:
            self.nombre_actual = nombre
            self.animacion_actual = self.animaciones[nombre]
            self.animacion_actual.reiniciar()

    def actualizar(self, delta_tiempo):
        if self.animacion_actual:
            self.animacion_actual.actualizar(delta_tiempo)

    def get_imagen_actual(self):
        if self.animacion_actual:
            return self.animacion_actual.get_fotograma_actual()
        return None
    
    def esta_terminada(self):
        if self.animacion_actual:
            return self.animacion_actual.terminada
        return True