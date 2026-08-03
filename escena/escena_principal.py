# escena/escena_principal.py

import pygame
from juego.motor_juego import MotorJuego
from grafica.dibujador import DibujadorEscena

class EscenaPrincipal:
    """
    Maneja el input continuo del jugador y el renderizado 2D lateral.
    Flujo: Input (Mantenido) -> Update (Físicas 60fps) -> Render (Cámara)
    """
    def __init__(self):
        # Obtenemos el tamaño real de la pantalla que configuramos en main.py
        pantalla_info = pygame.display.get_surface()
        self.ancho_pantalla = pantalla_info.get_width()
        self.alto_pantalla = pantalla_info.get_height()

        # En un juego lateral, el nivel es mucho más ancho que la pantalla
        self.ancho_nivel = 3000
        self.alto_nivel = self.alto_pantalla
        
        # Inicializamos los nuevos motores
        self.juego = MotorJuego(self.ancho_nivel, self.alto_nivel)
        self.dibujador = DibujadorEscena(self.ancho_pantalla, self.alto_pantalla)

        self.HUD_ALTO = 70
        self.fuente_hud = pygame.font.SysFont('arial', 18, bold=True)
        self.fuente_grande = pygame.font.SysFont('arial', 60, bold=True)
        self.fuente_chica = pygame.font.SysFont('arial', 20)

        # Iniciar el primer nivel
        self.juego.inicializar_nivel()

    def input(self, evento):
        """Procesa eventos de una sola pulsación (ej: Reiniciar)."""
        if evento.type == pygame.KEYDOWN:
            # Reiniciar partida si estamos en Game Over
            if evento.key == pygame.K_r and self.juego.esta_terminado():
                self.juego.inicializar_nivel()

    def update(self):
        """Actualiza las físicas y lee las teclas mantenidas presionadas."""
        if self.juego.esta_terminado():
            return

        tito = self.juego.get_tito()
        
        # LECTURA DE TECLAS CONTINUAS (Para correr de forma fluida)
        teclas = pygame.key.get_pressed()

        # Movimiento horizontal
        if teclas[pygame.K_a] or teclas[pygame.K_LEFT]:
            tito.intentar_moverse("IZQUIERDA")
        elif teclas[pygame.K_d] or teclas[pygame.K_RIGHT]:
            tito.intentar_moverse("DERECHA")
        else:
            tito.intentar_moverse("NINGUNA") # Frenar

        # Salto
        if teclas[pygame.K_w] or teclas[pygame.K_UP] or teclas[pygame.K_SPACE]:
            tito.intentar_saltar()

        # Ataque con Hacha
        if teclas[pygame.K_j] or teclas[pygame.K_e]:
            tito.intentar_atacar()

        # Actualizar físicas del motor (Asumimos ~60 FPS, así que delta_tiempo es 1/60)
        self.juego.update(1.0 / 60.0)

    def render(self, pantalla):
        """Dibuja todos los elementos en pantalla ajustados por la cámara."""
        # 1. Limpiar pantalla
        pantalla.fill((0, 0, 0))
        
        tito = self.juego.get_tito()

        # 2. Actualizar Cámara siguiendo a Tito
        self.dibujador.actualizar_camara(tito.logica.getX(), tito.logica.getY())

        # 3. Dibujar Capas del Mundo
        self.dibujador.renderizar_fondo(pantalla)
        self.dibujador.renderizar_plataformas(pantalla, self.juego.get_plataformas())

        # 4. Dibujar Enemigos
        for enemigo in self.juego.get_enemigos():
            self.dibujador.renderizar_entidad(pantalla, enemigo.get_grafica(), enemigo.animaciones)

        # 5. Dibujar a Tito
        self.dibujador.renderizar_entidad(pantalla, tito.get_grafica(), tito.animaciones)

        # (OPCIONAL/DEBUG): Dibujar la Hitbox del hacha en rojo para que veas dónde golpea
        if tito.atacando_ahora:
            h = tito.hitbox_ataque
            cam_x = self.dibujador.camara_x
            cam_y = self.dibujador.camara_y
            pygame.draw.rect(pantalla, (255, 0, 0), (h.x - cam_x, h.y - cam_y, h.ancho, h.alto), 2)

        # 6. Dibujar Interfaz (HUD)
        self._dibujarHUD(pantalla)

        # 7. Pantalla de fin de juego
        if self.juego.esta_terminado():
            overlay = pygame.Surface((self.ancho_pantalla, self.alto_pantalla), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, 180))
            pantalla.blit(overlay, (0, 0))

            if self.juego.es_ganador():
                texto = self.fuente_grande.render('¡ZONA DESPEJADA!', True, (255, 235, 60))
            else:
                texto = self.fuente_grande.render('HAS CAÍDO EN BATALLA', True, (240, 70, 70))

            rect = texto.get_rect(center=(self.ancho_pantalla // 2, self.alto_pantalla // 2 - 20))
            pantalla.blit(texto, rect)

            sub = self.fuente_chica.render('Presiona R para reintentar', True, (230, 230, 230))
            sub_rect = sub.get_rect(center=(self.ancho_pantalla // 2, self.alto_pantalla // 2 + 50))
            pantalla.blit(sub, sub_rect)

    def _dibujarHUD(self, pantalla):
        """Dibuja la interfaz de usuario adaptada al combate."""
        # Fondo oscuro para el HUD
        pygame.draw.rect(pantalla, (25, 25, 35, 200), (0, 0, self.ancho_pantalla, self.HUD_ALTO))
        
        # Línea divisoria
        pygame.draw.line(pantalla, (100, 100, 120), (0, self.HUD_ALTO), (self.ancho_pantalla, self.HUD_ALTO), 2)

        # Título
        titulo = self.fuente_hud.render("TITO'S DESCENT (ACCIÓN)", True, (255, 255, 255))
        pantalla.blit(titulo, (14, 8))

        # Estadísticas de Tito
        tito = self.juego.get_tito()
        stats = tito.stats

        # HP (Vida)
        hp_texto = f"VIDA: {int(stats.getHP())} / {int(stats.getHPMax())}"
        txt_hp = self.fuente_hud.render(hp_texto, True, (255, 100, 100))
        pantalla.blit(txt_hp, (14, 35))

        # Controles
        controles = self.fuente_chica.render('A/D: Correr  |  W/ESPACIO: Saltar  |  J: Hachazo', True, (170, 170, 180))
        pantalla.blit(controles, (self.ancho_pantalla - 500, 35))