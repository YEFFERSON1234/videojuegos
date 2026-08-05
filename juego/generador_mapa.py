import random

class GeneradorMapa:
    def __init__(self, ancho_pantalla, alto_pantalla, tamano_tile=32):
        self.ancho = ancho_pantalla
        self.alto = alto_pantalla
        self.tamano_tile = tamano_tile

    def generar_nivel_1_basico(self):
        """Nivel 1: El tutorial original."""
        plataformas = [{'x': 0, 'y': self.alto - 50, 'ancho': self.ancho, 'alto': 50}]
        
        plataformas.extend([
            {'x': 300, 'y': self.alto - 180, 'ancho': 200, 'alto': 20},
            {'x': 650, 'y': self.alto - 280, 'ancho': 250, 'alto': 20},
            {'x': 1000, 'y': self.alto - 150, 'ancho': 150, 'alto': 20},
            {'x': 1350, 'y': self.alto - 200, 'ancho': 160, 'alto': 20},
            {'x': 1600, 'y': self.alto - 300, 'ancho': 160, 'alto': 20},
            {'x': 1850, 'y': self.alto - 220, 'ancho': 200, 'alto': 20},
            {'x': 2350, 'y': self.alto - 190, 'ancho': 260, 'alto': 20},
        ])

        enemigos = [
            {'x': 400, 'y': self.alto - 250, 'tipo': 'Goblin'},
            {'x': 750, 'y': self.alto - 350, 'tipo': 'Mutante'},
            {'x': 1100, 'y': self.alto - 250, 'tipo': 'Cultista'},
            {'x': 1650, 'y': self.alto - 400, 'tipo': 'Goblin'},
            {'x': 2000, 'y': self.alto - 300, 'tipo': 'Mutante'},
            {'x': 2450, 'y': self.alto - 250, 'tipo': 'Cultista'},
        ]

        return {
            'plataformas': plataformas,
            'enemigos': enemigos,
            'spawn': (100, self.alto - 150),
            'meta': (self.ancho - 120, 0), 
            'tipo': 'Bosque Básico'
        }

    def generar_nivel_2_pozos(self):
        """Nivel 2: Introduce grandes agujeros y saltos precisos en altura."""
        plataformas = []
        
        plataformas.extend([
            {'x': 0, 'y': self.alto - 50, 'ancho': 400, 'alto': 50},       
            {'x': 1100, 'y': self.alto - 50, 'ancho': 300, 'alto': 50},    
            {'x': 2400, 'y': self.alto - 50, 'ancho': self.ancho - 2400, 'alto': 50}, 
        ])
        
        plataformas.extend([
            {'x': 500, 'y': self.alto - 150, 'ancho': 120, 'alto': 20},
            {'x': 700, 'y': self.alto - 280, 'ancho': 120, 'alto': 20}, 
            {'x': 900, 'y': self.alto - 150, 'ancho': 120, 'alto': 20},
            {'x': 1500, 'y': self.alto - 200, 'ancho': 150, 'alto': 20},
            {'x': 1750, 'y': self.alto - 350, 'ancho': 120, 'alto': 20}, 
            {'x': 1950, 'y': self.alto - 450, 'ancho': 120, 'alto': 20}, 
            {'x': 2200, 'y': self.alto - 250, 'ancho': 150, 'alto': 20}, 
        ])

        enemigos = [
            {'x': 250, 'y': self.alto - 150, 'tipo': 'Goblin'},
            {'x': 1200, 'y': self.alto - 150, 'tipo': 'Mutante'},
            {'x': 2600, 'y': self.alto - 150, 'tipo': 'Cultista'},
            {'x': 2800, 'y': self.alto - 150, 'tipo': 'Mutante'},
        ]

        return {
            'plataformas': plataformas,
            'enemigos': enemigos,
            'spawn': (100, self.alto - 150),
            'meta': (self.ancho - 120, 0),
            'tipo': 'Abismo Fragmentado'
        }

    def generar_nivel_3_ascension(self):
        """Nivel 3: Más enfocado en subir, con caída final a la meta segura."""
        plataformas = [{'x': 0, 'y': self.alto - 50, 'ancho': 400, 'alto': 50}] 
        
        plataformas.extend([
            {'x': 450, 'y': self.alto - 150, 'ancho': 120, 'alto': 20},
            {'x': 200, 'y': self.alto - 300, 'ancho': 120, 'alto': 20},
            {'x': 500, 'y': self.alto - 450, 'ancho': 150, 'alto': 20},
            {'x': 800, 'y': self.alto - 350, 'ancho': 150, 'alto': 20},
            {'x': 1100, 'y': self.alto - 250, 'ancho': 120, 'alto': 20},
            {'x': 1400, 'y': self.alto - 400, 'ancho': 200, 'alto': 20},
            {'x': 1800, 'y': self.alto - 200, 'ancho': 150, 'alto': 20},
            {'x': 2100, 'y': self.alto - 300, 'ancho': 150, 'alto': 20},
            {'x': 2400, 'y': self.alto - 50, 'ancho': self.ancho - 2400, 'alto': 50}, 
        ])

        enemigos = [
            {'x': 470, 'y': self.alto - 250, 'tipo': 'Goblin'},
            {'x': 820, 'y': self.alto - 450, 'tipo': 'Mutante'},
            {'x': 1420, 'y': self.alto - 500, 'tipo': 'Cultista'},
            {'x': 2500, 'y': self.alto - 150, 'tipo': 'Goblin'},
        ]

        return {
            'plataformas': plataformas,
            'enemigos': enemigos,
            'spawn': (100, self.alto - 150),
            'meta': (self.ancho - 120, 0), 
            'tipo': 'Ascensión'
        }

    def generar_nivel_4_islas(self):
        """Nivel 4: Sin suelo principal, pero con isla final baja para la meta."""
        plataformas = [
            {'x': 50, 'y': self.alto - 200, 'ancho': 250, 'alto': 20},
            {'x': 450, 'y': self.alto - 300, 'ancho': 150, 'alto': 20},
            {'x': 750, 'y': self.alto - 150, 'ancho': 200, 'alto': 20},
            {'x': 1100, 'y': self.alto - 350, 'ancho': 120, 'alto': 20},
            {'x': 1350, 'y': self.alto - 200, 'ancho': 180, 'alto': 20},
            {'x': 1700, 'y': self.alto - 150, 'ancho': 150, 'alto': 20},
            {'x': 2000, 'y': self.alto - 300, 'ancho': 250, 'alto': 20},
            {'x': 2400, 'y': self.alto - 50, 'ancho': self.ancho - 2400, 'alto': 50},
        ]

        enemigos = [
            {'x': 100, 'y': self.alto - 300, 'tipo': 'Goblin'},
            {'x': 800, 'y': self.alto - 250, 'tipo': 'Cultista'},
            {'x': 1400, 'y': self.alto - 300, 'tipo': 'Mutante'},
            {'x': 2100, 'y': self.alto - 400, 'tipo': 'Goblin'},
        ]

        return {
            'plataformas': plataformas,
            'enemigos': enemigos,
            'spawn': (100, self.alto - 250),
            'meta': (self.ancho - 120, 0),
            'tipo': 'Islas Flotantes'
        }

    def generar_nivel_5_cueva_aleatoria(self):
        """Nivel 5: Generación procedural básica (Cueva caótica)."""
        plataformas = [{'x': 0, 'y': self.alto - 50, 'ancho': self.ancho, 'alto': 50}]
        enemigos = []
        
        x_actual = 300
        for _ in range(12):
            y_plat = random.randint(self.alto - 500, self.alto - 150) 
            ancho_plat = random.randint(100, 250)
            plataformas.append({'x': x_actual, 'y': y_plat, 'ancho': ancho_plat, 'alto': 20})
            
            # Un 50% de probabilidad de que aparezca un enemigo resguardando esta plataforma
            if random.random() > 0.5:
                tipo = random.choice(['Goblin', 'Mutante', 'Cultista'])
                enemigos.append({'x': x_actual + 20, 'y': y_plat - 100, 'tipo': tipo})

            x_actual += random.randint(150, 300) 
            
            if x_actual > self.ancho - 300:
                break

        return {
            'plataformas': plataformas,
            'enemigos': enemigos,
            'spawn': (100, self.alto - 150),
            'meta': (self.ancho - 120, 0),
            'tipo': 'Cueva Aleatoria'
        }

    def obtener_nivel(self, numero_nivel):
        """Enrutador principal."""
        if numero_nivel == 1:
            return self.generar_nivel_1_basico()
        elif numero_nivel == 2:
            return self.generar_nivel_2_pozos()
        elif numero_nivel == 3:
            return self.generar_nivel_3_ascension()
        elif numero_nivel == 4:
            return self.generar_nivel_4_islas()
        else:
            return self.generar_nivel_5_cueva_aleatoria()   