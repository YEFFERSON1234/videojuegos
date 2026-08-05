import math
import pygame

from grafica.animacion import Animacion, GestorAnimaciones
# Utilidades de dibujo esquelético (huesos = rectángulos rotados)

def _punto_extremo(pivote, largo, angulo_grados):
    cx, cy = pivote
    rad = math.radians(angulo_grados)
    x = cx + largo * math.sin(rad)
    y = cy + largo * math.cos(rad)
    return (x, y)

def _hueso(superficie, color, pivote, largo, angulo_grados, grosor):
    cx, cy = pivote
    ex, ey = _punto_extremo(pivote, largo, angulo_grados)
    dx, dy = ex - cx, ey - cy
    dist = math.hypot(dx, dy) or 1.0
    px, py = -dy / dist * grosor / 2, dx / dist * grosor / 2
    puntos = [
        (cx + px, cy + py), (cx - px, cy - py),
        (ex - px, ey - py), (ex + px, ey + py)
    ]
    pygame.draw.polygon(superficie, color, puntos)
    pygame.draw.polygon(superficie, _oscurecer(color, 0.75), puntos, 1)
    return (ex, ey)

def _oscurecer(color, factor):
    return tuple(max(0, int(c * factor)) for c in color[:3])

def _aclarar(color, cantidad):
    return tuple(min(255, c + cantidad) for c in color[:3])

def _dibujar_humanoide(w, h, paleta, pose, rasgos):
    surf = pygame.Surface((w, h), pygame.SRCALPHA)

    agacharse = pose.get("agacharse", 0.0)         
    inclinacion = pose.get("inclinacion", 0.0)       
    cabeza_dy = pose.get("cabeza_dy", 0.0)
    pierna_i = pose.get("pierna_i", 0.0)
    pierna_d = pose.get("pierna_d", 0.0)
    brazo_i = pose.get("brazo_i", 10.0)
    brazo_d = pose.get("brazo_d", -10.0)
    antebrazo_d = pose.get("antebrazo_d", 0.0)
    tinte_dano = pose.get("tinte_dano", 0.0)         
    caido = pose.get("caido", False)
    cx = w / 2.0
    cadera_y = h * 0.56 + agacharse * h * 0.06
    hombro_y = h * 0.30 + agacharse * h * 0.03
    cuello_y = h * 0.20 + agacharse * h * 0.02
    cabeza_y = h * 0.115 + cabeza_dy
    radio_cabeza = w * 0.20
    grosor_pierna = w * 0.16
    grosor_brazo = w * 0.13
    largo_pierna = h * 0.34
    largo_brazo = h * 0.22
    piel = paleta["piel"]
    ropa = paleta["ropa"]
    detalle = paleta["detalle"]
    arma_color = paleta.get("arma", (170, 170, 180))
    _hueso(surf, _oscurecer(piel, 0.8), (cx - w * 0.09, cadera_y), largo_pierna, pierna_i, grosor_pierna)
    _hueso(surf, piel, (cx + w * 0.09, cadera_y), largo_pierna, pierna_d, grosor_pierna)
    if rasgos.get("capucha"):
        puntos_tunica = [
            (cx - w * 0.30, cadera_y + h * 0.10),
            (cx + w * 0.30, cadera_y + h * 0.10),
            (cx + w * 0.20, hombro_y),
            (cx - w * 0.20, hombro_y),
        ]
        pygame.draw.polygon(surf, ropa, puntos_tunica)

    ancho_torso = w * 0.44
    torso_rect = [
        (cx - ancho_torso / 2, hombro_y),
        (cx + ancho_torso / 2, hombro_y),
        (cx + ancho_torso / 2 * 0.85, cadera_y),
        (cx - ancho_torso / 2 * 0.85, cadera_y),
    ]
    pygame.draw.polygon(surf, ropa, torso_rect)
    pygame.draw.polygon(surf, _oscurecer(ropa, 0.7), torso_rect, 2)
    pygame.draw.line(surf, detalle, (cx - ancho_torso / 2 * 0.85, cadera_y - 3),
                     (cx + ancho_torso / 2 * 0.85, cadera_y - 3), max(2, int(w * 0.05)))
    _hueso(surf, piel, (cx - w * 0.20, hombro_y), largo_brazo * 0.9, brazo_i, grosor_brazo)
    if rasgos.get("capucha"):
        pygame.draw.circle(surf, ropa, (int(cx), int(cabeza_y + radio_cabeza * 0.2)), int(radio_cabeza * 1.05))
        pygame.draw.circle(surf, (10, 10, 12), (int(cx), int(cabeza_y + radio_cabeza * 0.3)), int(radio_cabeza * 0.55))
        color_ojo = (255, 60, 40) if not caido else (60, 20, 20)
        pygame.draw.circle(surf, color_ojo, (int(cx - radio_cabeza * 0.22), int(cabeza_y + radio_cabeza * 0.3)), 2)
        pygame.draw.circle(surf, color_ojo, (int(cx + radio_cabeza * 0.22), int(cabeza_y + radio_cabeza * 0.3)), 2)
    else:
        pygame.draw.circle(surf, piel, (int(cx), int(cabeza_y)), int(radio_cabeza))
        pygame.draw.circle(surf, _oscurecer(piel, 0.8), (int(cx), int(cabeza_y)), int(radio_cabeza), 1)

        mirando = 1  
        ox = radio_cabeza * 0.35 * mirando
        color_ojo = (255, 255, 255) if not caido else (40, 40, 40)
        pupila = (10, 10, 10)
        if tinte_dano <= 0:
            pygame.draw.circle(surf, color_ojo, (int(cx + ox), int(cabeza_y - 2)), max(2, int(radio_cabeza * 0.28)))
            pygame.draw.circle(surf, pupila, (int(cx + ox + 1), int(cabeza_y - 2)), max(1, int(radio_cabeza * 0.12)))
        else:
            pygame.draw.line(surf, (20, 20, 20), (cx + ox - 3, cabeza_y - 2), (cx + ox + 3, cabeza_y - 2), 2)

        if rasgos.get("tusks"):
            pygame.draw.polygon(surf, (245, 240, 225), [
                (cx + ox - 4, cabeza_y + radio_cabeza * 0.55),
                (cx + ox - 8, cabeza_y + radio_cabeza * 1.05),
                (cx + ox, cabeza_y + radio_cabeza * 0.6)])
            pygame.draw.polygon(surf, (230, 225, 210), [
                (cx + ox + 6, cabeza_y + radio_cabeza * 0.55),
                (cx + ox + 10, cabeza_y + radio_cabeza * 1.0),
                (cx + ox + 2, cabeza_y + radio_cabeza * 0.6)])

        if rasgos.get("cuernos"):
            pygame.draw.polygon(surf, detalle, [
                (cx - radio_cabeza * 0.6, cabeza_y - radio_cabeza * 0.6),
                (cx - radio_cabeza * 1.3, cabeza_y - radio_cabeza * 1.5),
                (cx - radio_cabeza * 0.2, cabeza_y - radio_cabeza * 0.9)])
            pygame.draw.polygon(surf, detalle, [
                (cx + radio_cabeza * 0.6, cabeza_y - radio_cabeza * 0.6),
                (cx + radio_cabeza * 1.3, cabeza_y - radio_cabeza * 1.5),
                (cx + radio_cabeza * 0.2, cabeza_y - radio_cabeza * 0.9)])
    codo = _hueso(surf, piel, (cx + w * 0.20, hombro_y), largo_brazo, brazo_d, grosor_brazo)
    mano = _hueso(surf, piel, codo, largo_brazo * 0.85, brazo_d + antebrazo_d, grosor_brazo * 0.85)

    if rasgos.get("hacha"):
        ang = brazo_d + antebrazo_d
        mx, my = mano
        rad = math.radians(ang)
        dir_x, dir_y = math.sin(rad), math.cos(rad)
        perp_x, perp_y = -dir_y, dir_x
        mango_fin = (mx + dir_x * w * 0.30, my + dir_y * w * 0.30)
        pygame.draw.line(surf, (90, 60, 35), (mx, my), mango_fin, max(2, int(w * 0.045)))
        hoja = [
            (mango_fin[0] + perp_x * w * 0.02, mango_fin[1] + perp_y * w * 0.02),
            (mango_fin[0] + perp_x * w * 0.30 + dir_x * w * 0.05,
             mango_fin[1] + perp_y * w * 0.30 + dir_y * w * 0.05),
            (mango_fin[0] + dir_x * w * 0.22, mango_fin[1] + dir_y * w * 0.22),
            (mango_fin[0] - perp_x * w * 0.20 + dir_x * w * 0.02,
             mango_fin[1] - perp_y * w * 0.20 + dir_y * w * 0.02),
        ]
        pygame.draw.polygon(surf, arma_color, hoja)
        pygame.draw.polygon(surf, _oscurecer(arma_color, 0.6), hoja, 1)

    elif rasgos.get("daga"):
        ang = brazo_d + antebrazo_d
        mx, my = mano
        punta = _punto_extremo((mx, my), w * 0.22, ang)
        pygame.draw.line(surf, arma_color, (mx, my), punta, max(2, int(w * 0.06)))

    elif rasgos.get("staff"):
        ang = brazo_d + antebrazo_d
        mx, my = mano
        punta = _punto_extremo((mx, my), h * 0.42, ang)
        pygame.draw.line(surf, (110, 80, 50), (mx, my), punta, max(2, int(w * 0.05)))
        pygame.draw.circle(surf, (170, 60, 220), (int(punta[0]), int(punta[1])), max(3, int(w * 0.09)))
        pygame.draw.circle(surf, (230, 170, 255), (int(punta[0]), int(punta[1])), max(2, int(w * 0.05)))

    elif rasgos.get("garras"):
        ang = brazo_d + antebrazo_d
        mx, my = mano
        for despl in (-6, 0, 6):
            rad = math.radians(ang)
            gx = mx + math.sin(rad) * w * 0.16 + despl * math.cos(rad)
            gy = my + math.cos(rad) * w * 0.16 - despl * math.sin(rad)
            pygame.draw.line(surf, (230, 230, 235), (mx, my), (gx, gy), 2)
    if tinte_dano > 0:
        overlay = pygame.Surface((w, h), pygame.SRCALPHA)
        overlay.fill((255, 60, 60, int(140 * tinte_dano)))
        surf.blit(overlay, (0, 0))
    if inclinacion != 0:
        surf = pygame.transform.rotate(surf, -inclinacion)

    return surf
# Constructores de animaciones por tipo de personaje


def _construir_animaciones(w, h, paleta, rasgos, tiempos):
    gestor = GestorAnimaciones()
    # Parado
    frames_idle = []
    for i in range(4):
        t = i / 4.0
        bob = math.sin(t * 2 * math.pi) * 1.5
        pose = {
            "pierna_i": 0.0,
            "pierna_d": 0.0,
            "brazo_i": 5.0,
            "brazo_d": -5.0,
            "cabeza_dy": bob,
            "agacharse": 0.0
        }
        frames_idle.append(_dibujar_humanoide(w, h, paleta, pose, rasgos))
    frames_correr = []
    n = 6
    for i in range(n):
        t = i / n
        fase = math.sin(t * 2 * math.pi) * 38
        contra = math.sin(t * 2 * math.pi + math.pi) * 30
        bob = abs(math.sin(t * 2 * math.pi)) * 3.0
        pose = {"pierna_i": fase, "pierna_d": -fase, "brazo_i": contra * 0.6,
                "brazo_d": -contra, "cabeza_dy": -bob, "agacharse": 0.05}
        frames_correr.append(_dibujar_humanoide(w, h, paleta, pose, rasgos))
    pose_salto = {"pierna_i": 25, "pierna_d": 40, "brazo_i": -30, "brazo_d": -110,
                  "antebrazo_d": 20, "agacharse": 0.1}
    frame_salto = _dibujar_humanoide(w, h, paleta, pose_salto, rasgos)
    pose_caida = {"pierna_i": -15, "pierna_d": -25, "brazo_i": 20, "brazo_d": -20,
                  "antebrazo_d": -10, "agacharse": 0.0}
    frame_caida = _dibujar_humanoide(w, h, paleta, pose_caida, rasgos)
    frames_ataque = []
    secuencia = [
        {"brazo_d": -140, "antebrazo_d": 40, "pierna_i": -10, "pierna_d": 15, "inclinacion": -4},
        {"brazo_d": -60, "antebrazo_d": -10, "pierna_i": 5, "pierna_d": -10, "inclinacion": 6},
        {"brazo_d": 30, "antebrazo_d": -30, "pierna_i": 10, "pierna_d": -5, "inclinacion": 10},
        {"brazo_d": -10, "antebrazo_d": 0, "pierna_i": 4, "pierna_d": -4, "inclinacion": 0},
    ]
    for pose_parcial in secuencia:
        pose = {"brazo_i": -20, "agacharse": 0.03}
        pose.update(pose_parcial)
        frames_ataque.append(_dibujar_humanoide(w, h, paleta, pose, rasgos))

    frames_hurt = []
    for tinte in (1.0, 0.5):
        pose = {"pierna_i": -15, "pierna_d": 10, "brazo_i": -30, "brazo_d": 40,
                "inclinacion": -10, "tinte_dano": tinte}
        frames_hurt.append(_dibujar_humanoide(w, h, paleta, pose, rasgos))
    pose_muerto = {"pierna_i": 0, "pierna_d": 0, "brazo_i": 90, "brazo_d": -90,
                   "inclinacion": 88, "caido": True}
    frame_muerto = _dibujar_humanoide(w, h, paleta, pose_muerto, rasgos)

    gestor.agregar_animacion("IDLE", Animacion(frames_idle, tiempos["idle"], loop=True))
    gestor.agregar_animacion("CORRIENDO", Animacion(frames_correr, tiempos["correr"], loop=True))
    gestor.agregar_animacion("SALTANDO", Animacion([frame_salto], 0.5, loop=True))
    gestor.agregar_animacion("CAYENDO", Animacion([frame_caida], 0.5, loop=True))
    gestor.agregar_animacion("ATACANDO", Animacion(frames_ataque, tiempos["ataque"], loop=False))
    gestor.agregar_animacion("HURT", Animacion(frames_hurt, 0.12, loop=False))
    gestor.agregar_animacion("MUERTO", Animacion([frame_muerto], 1.0, loop=False))

    gestor.cambiar_animacion("IDLE")
    return gestor

def crear_animaciones_tito():
    """Tito: guerrero-ogro protagonista. Piel azulada, armadura oscura, hacha."""
    paleta = {"piel": (76, 120, 150), "ropa": (40, 45, 60), "detalle": (150, 130, 60),
              "arma": (200, 200, 210)}
    rasgos = {"tusks": True, "hacha": True}
    tiempos = {"idle": 0.22, "correr": 0.07, "ataque": 0.075}
    return _construir_animaciones(56, 78, paleta, rasgos, tiempos)

def crear_animaciones_enemigo(tipo):
    """Devuelve el GestorAnimaciones adecuado según el tipo de enemigo."""
    tipo_normalizado = (tipo or "").strip().lower()

    if tipo_normalizado == "goblin":
        paleta = {"piel": (90, 150, 70), "ropa": (90, 65, 40), "detalle": (140, 120, 40),
                  "arma": (150, 150, 155)}
        rasgos = {"daga": True}
        tiempos = {"idle": 0.20, "correr": 0.09, "ataque": 0.09}
        return _construir_animaciones(40, 54, paleta, rasgos, tiempos)

    if tipo_normalizado == "mutante":
        paleta = {"piel": (120, 90, 140), "ropa": (60, 40, 70), "detalle": (200, 60, 60),
                  "arma": (230, 230, 235)}
        rasgos = {"garras": True, "cuernos": True}
        tiempos = {"idle": 0.24, "correr": 0.10, "ataque": 0.08}
        return _construir_animaciones(48, 66, paleta, rasgos, tiempos)

    if tipo_normalizado == "cultista":
        paleta = {"piel": (60, 50, 55), "ropa": (35, 15, 20), "detalle": (150, 30, 30),
                  "arma": (170, 60, 220)}
        rasgos = {"capucha": True, "staff": True}
        tiempos = {"idle": 0.26, "correr": 0.11, "ataque": 0.10}
        return _construir_animaciones(44, 62, paleta, rasgos, tiempos)

    paleta = {"piel": (140, 140, 140), "ropa": (80, 80, 90), "detalle": (120, 120, 120),
              "arma": (180, 180, 180)}
    rasgos = {"daga": True}
    tiempos = {"idle": 0.20, "correr": 0.09, "ataque": 0.09}
    return _construir_animaciones(40, 54, paleta, rasgos, tiempos)