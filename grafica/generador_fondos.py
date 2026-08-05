import pygame
import random

class GeneradorFondos:
    def __init__(self, ancho_pantalla, alto_pantalla):
        self.w = ancho_pantalla
        self.h = alto_pantalla

    def generar(self, tema="nocturno"):
        """
        Devuelve una tupla con dos capas: (fondo_estatico, capa_parallax).
        """
        if tema == "cueva":
            return self._tema_cueva()
        elif tema == "cielo":
            return self._tema_cielo()
        elif tema == "ocaso":
            return self._tema_ocaso()
        elif tema == "abismo":
            return self._tema_abismo()
        else:
            return self._tema_nocturno()

    def _tema_nocturno(self):
        superficie = pygame.Surface((self.w, self.h))
        self._pintar_degradado(superficie, (18, 16, 32), (58, 40, 70))
        pygame.draw.circle(superficie, (230, 225, 200), (int(self.w * 0.78), int(self.h * 0.22)), 46)
        random.seed(7)
        for _ in range(140):
            x, y = random.randint(0, self.w - 1), random.randint(0, int(self.h * 0.6))
            pygame.draw.circle(superficie, (200, 200, 220), (x, y), random.choice([1, 2]))
        parallax = pygame.Surface((self.w, self.h), pygame.SRCALPHA)
        random.seed(21)
        puntos = [(0, self.h)]
        x = 0
        while x <= self.w:
            x += random.randint(60, 140)
            puntos.append((min(x, self.w), int(self.h * 0.78) - random.randint(int(self.h * 0.1), int(self.h * 0.3))))
        puntos.append((self.w, self.h))
        pygame.draw.polygon(parallax, (26, 22, 40, 235), puntos)

        return superficie, parallax

    def _tema_cueva(self):
        superficie = pygame.Surface((self.w, self.h))
        self._pintar_degradado(superficie, (10, 10, 12), (30, 25, 30))
        random.seed(42)
        for _ in range(15):
            x = random.randint(0, self.w)
            y = random.randint(int(self.h * 0.4), int(self.h * 0.9))
            pygame.draw.circle(superficie, (255, 50, 50), (x, y), 2)
            pygame.draw.circle(superficie, (255, 50, 50), (x + 8, y), 2)
        parallax = pygame.Surface((self.w, self.h), pygame.SRCALPHA)
        puntos = [(0, 0)]
        x = 0
        while x <= self.w:
            x += random.randint(40, 100)
            puntos.append((min(x, self.w), random.randint(50, 200)))
        puntos.append((self.w, 0))
        pygame.draw.polygon(parallax, (20, 18, 25, 255), puntos)

        return superficie, parallax
    def _tema_cielo(self):
        superficie = pygame.Surface((self.w, self.h))
        self._pintar_degradado(superficie, (40, 100, 180), (220, 150, 80))
        pygame.draw.circle(superficie, (255, 240, 200), (int(self.w * 0.2), int(self.h * 0.5)), 80)
        parallax = pygame.Surface((self.w, self.h), pygame.SRCALPHA)
        random.seed(99)
        for _ in range(8):
            nx = random.randint(0, self.w)
            ny = random.randint(int(self.h * 0.1), int(self.h * 0.6))
            for _ in range(5):
                cx = nx + random.randint(-40, 40)
                cy = ny + random.randint(-20, 20)
                radio = random.randint(30, 70)
                pygame.draw.circle(parallax, (255, 255, 255, 180), (cx, cy), radio)

        for _ in range(12):
            ax = random.randint(0, self.w)
            ay = random.randint(int(self.h * 0.1), int(self.h * 0.4))
            pygame.draw.arc(parallax, (60, 40, 30, 120), (ax, ay, 20, 15), 0, 3.14, 2)
            pygame.draw.arc(parallax, (60, 40, 30, 120), (ax + 18, ay, 20, 15), 0, 3.14, 2)

        return superficie, parallax
    def _tema_ocaso(self):
        superficie = pygame.Surface((self.w, self.h))
        self._pintar_degradado(superficie, (45, 15, 40), (200, 90, 40))
        pygame.draw.circle(superficie, (255, 120, 60), (int(self.w * 0.8), int(self.h * 0.7)), 120)
        parallax = pygame.Surface((self.w, self.h), pygame.SRCALPHA)
        random.seed(15)
        for _ in range(7):
            ix = random.randint(0, self.w)
            iy = random.randint(int(self.h * 0.2), int(self.h * 0.7))
            iancho = random.randint(100, 250)
            ialto = random.randint(40, 80)
            pygame.draw.ellipse(parallax, (25, 15, 30, 240), (ix, iy, iancho, ialto))
            pygame.draw.rect(parallax, (25, 15, 30, 240), (ix + iancho//3, iy - 20, 30, 40))

        return superficie, parallax
    def _tema_abismo(self):
        superficie = pygame.Surface((self.w, self.h))
        self._pintar_degradado(superficie, (10, 5, 5), (80, 15, 15))
        
        for _ in range(20):
            bx = random.randint(0, self.w)
            by = random.randint(int(self.h * 0.5), self.h)
            pygame.draw.circle(superficie, (120, 20, 20, 10), (bx, by), random.randint(100, 200))

        parallax = pygame.Surface((self.w, self.h), pygame.SRCALPHA)
        random.seed(66)
        puntos = [(0, self.h)]
        x = 0
        while x <= self.w:
            x += random.randint(40, 90)
            puntos.append((min(x, self.w), int(self.h * 0.9) - random.randint(int(self.h * 0.2), int(self.h * 0.5))))
        puntos.append((self.w, self.h))
        pygame.draw.polygon(parallax, (15, 5, 5, 255), puntos)

        for _ in range(80):
            cx = random.randint(0, self.w)
            cy = random.randint(int(self.h * 0.3), self.h)
            radio = random.choice([1, 2, 3])
            pygame.draw.circle(parallax, (255, 150, 50, 200), (cx, cy), radio)

        return superficie, parallax

    def _pintar_degradado(self, superficie, color_arriba, color_abajo):
        for y in range(self.h):
            t = y / max(1, self.h)
            r = int(color_arriba[0] + (color_abajo[0] - color_arriba[0]) * t)
            g = int(color_arriba[1] + (color_abajo[1] - color_arriba[1]) * t)
            b = int(color_arriba[2] + (color_abajo[2] - color_arriba[2]) * t)
            pygame.draw.line(superficie, (r, g, b), (0, y), (self.w, y))