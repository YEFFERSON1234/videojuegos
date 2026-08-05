import pygame
from juego.motor_juego import MotorJuego
from grafica.dibujador import DibujadorEscena

class EscenaPrincipal:
    def __init__(self):
        pantalla_info = pygame.display.get_surface()
        self.ancho_pantalla = pantalla_info.get_width()
        self.alto_pantalla = pantalla_info.get_height()

        self.ancho_nivel = 3000
        self.alto_nivel = self.alto_pantalla
        
        self.juego = MotorJuego(self.ancho_nivel, self.alto_nivel)
        self.dibujador = DibujadorEscena(self.ancho_pantalla, self.alto_pantalla)

        self.HUD_ALTO = 90
        self.fuente_hud = pygame.font.SysFont('arial', 18, bold=True)
        self.fuente_grande = pygame.font.SysFont('arial', 60, bold=True)
        self.fuente_chica = pygame.font.SysFont('arial', 20)
        self.juego.inicializar_nivel()
        self._actualizar_tema_fondo()
        
        pygame.mixer.init()
        pygame.mixer.music.load("escena/Acc.ogg")  
        pygame.mixer.music.set_volume(0.5)                  
        pygame.mixer.music.play(-1)                         


    def input(self, evento):
        if evento.type == pygame.KEYDOWN:
            
            if self.juego.esta_terminado() and self.juego.es_ganador() and evento.key == pygame.K_RETURN:
                if self.juego.es_juego_completado():
                    self.juego.nivel_actual = 1
                    self.juego.juego_completado = False
                else:
                    self.juego.nivel_actual += 1
                
                self.juego.inicializar_nivel()
                self._actualizar_tema_fondo() # Actualizamos el paisaje
                
            elif self.juego.esta_terminado() and not self.juego.es_ganador() and evento.key == pygame.K_r:
                self.juego.inicializar_nivel()

    def update(self):
        if self.juego.esta_terminado():
            return

        tito = self.juego.get_tito()
        teclas = pygame.key.get_pressed()

        # Movimiento horizontal con control estricto de reposo
        movimiento_activo = False
        if teclas[pygame.K_a] or teclas[pygame.K_LEFT]:
            tito.intentar_moverse("IZQUIERDA")
            movimiento_activo = True
        elif teclas[pygame.K_d] or teclas[pygame.K_RIGHT]:
            tito.intentar_moverse("DERECHA")
            movimiento_activo = True
            
        if not movimiento_activo:
            tito.intentar_moverse("QUIETO")  # Forzamos la señal explícita de alto

        if teclas[pygame.K_w] or teclas[pygame.K_UP] or teclas[pygame.K_SPACE]:
            tito.intentar_saltar()

        # Ataque con Hacha
        if teclas[pygame.K_j] or teclas[pygame.K_e]:
            tito.intentar_atacar()

        self.juego.update(1.0 / 60.0)

    def render(self, pantalla):
        pantalla.fill((0, 0, 0))
        
        tito = self.juego.get_tito()
        self.dibujador.actualizar_camara(tito.logica.getX(), tito.logica.getY())
        self.dibujador.renderizar_fondo(pantalla)
        self.dibujador.renderizar_plataformas(pantalla, self.juego.get_plataformas())
        self.dibujador.renderizar_meta(pantalla, self.juego.get_meta())
        for enemigo in self.juego.get_enemigos():
            self.dibujador.renderizar_entidad(pantalla, enemigo.get_grafica(), enemigo.animaciones)
        self.dibujador.renderizar_entidad(pantalla, tito.get_grafica(), tito.animaciones)
        if tito.atacando_ahora:
            h = tito.hitbox_ataque
            cam_x = self.dibujador.camara_x
            cam_y = self.dibujador.camara_y
            pygame.draw.rect(pantalla, (255, 0, 0), (h.x - cam_x, h.y - cam_y, h.ancho, h.alto), 2)
        self._dibujarHUD(pantalla)
        if self.juego.esta_terminado():
            overlay = pygame.Surface((self.ancho_pantalla, self.alto_pantalla), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, 180))
            pantalla.blit(overlay, (0, 0))

            if self.juego.es_juego_completado():
                texto = self.fuente_grande.render('¡HAS RESCATADO A TU PRINCESA!', True, (255, 215, 0))
                sub_texto = 'Tito y su tuntuna escapan del abismo. ¡VICTORIA TOTAL! (ENTER para reiniciar)'
            elif self.juego.es_ganador():
                texto = self.fuente_grande.render('¡ZONA DESPEJADA!', True, (255, 235, 60))
                sub_texto = 'Presiona ENTER para avanzar al siguiente nivel'
            else:
                texto = self.fuente_grande.render('HAS CAÍDO EN BATALLA', True, (240, 70, 70))
                sub_texto = 'Presiona R para reintentar este nivel'

            rect = texto.get_rect(center=(self.ancho_pantalla // 2, self.alto_pantalla // 2 - 20))
            pantalla.blit(texto, rect)

            sub = self.fuente_chica.render(sub_texto, True, (230, 230, 230))
            sub_rect = sub.get_rect(center=(self.ancho_pantalla // 2, self.alto_pantalla // 2 + 50))
            pantalla.blit(sub, sub_rect)

    def _dibujarHUD(self, pantalla):
        pygame.draw.rect(pantalla, (25, 25, 35, 200), (0, 0, self.ancho_pantalla, self.HUD_ALTO))
        pygame.draw.line(pantalla, (100, 100, 120), (0, self.HUD_ALTO), (self.ancho_pantalla, self.HUD_ALTO), 2)

        nivel_num = self.juego.get_nivel_actual()
        titulo = self.fuente_hud.render(f"TITO'S DESCENT  |  NIVEL {nivel_num}", True, (255, 255, 255))
        pantalla.blit(titulo, (14, 8))
        tito = self.juego.get_tito()
        stats = tito.stats

        hp_texto = f"VIDA: {int(stats.getHP())} / {int(stats.getHPMax())}"
        txt_hp = self.fuente_hud.render(hp_texto, True, (255, 100, 100))
        pantalla.blit(txt_hp, (14, 35))
        enemigos_texto = f"ENEMIGOS: {self.juego.enemigos_restantes()}"
        txt_enemigos = self.fuente_hud.render(enemigos_texto, True, (255, 210, 120))
        pantalla.blit(txt_enemigos, (240, 35))
        controles = self.fuente_chica.render('A/D: Correr  |  W/ESPACIO: Saltar  |  J: Hachazo', True, (170, 170, 180))
        pantalla.blit(controles, (self.ancho_pantalla - 500, 35))
        objetivo = self.fuente_chica.render('Llega al portal dorado al final de la mazmorra', True, (200, 190, 150))
        pantalla.blit(objetivo, (14, 60))

    def _actualizar_tema_fondo(self):

        nivel = self.juego.get_nivel_actual()
        
        if nivel == 1:
            tema = "nocturno"  
        elif nivel == 2:
            tema = "cueva"     
        elif nivel == 3:
            tema = "cielo"     
        elif nivel == 4:
            tema = "ocaso"     
        elif nivel == 5:
            tema = "abismo"    
        else:
            tema = "abismo"    
            
        self.dibujador.cargar_tema_nivel(tema)