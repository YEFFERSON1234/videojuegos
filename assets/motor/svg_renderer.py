from svgelements import Move, Line, QuadraticBezier, CubicBezier, Close, Arc

class SVGRenderer:
    def __init__(self, resolucion=10):
        # La resolución define cuántos puntos extraemos de una curva.
        # Mayor número = curva más suave pero más pesada de dibujar.
        self.resolucion = resolucion

    def flatten_path(self, path):
        poligonos = []
        puntos_actuales = []

        for segmento in path:
            if isinstance(segmento, Move):
                # Si hay puntos acumulados, cerramos la forma anterior
                if len(puntos_actuales) > 1:
                    poligonos.append(puntos_actuales)
                # Empezamos una nueva forma en la coordenada del Move
                puntos_actuales = [(segmento.end.x, segmento.end.y)]
            
            elif isinstance(segmento, Line):
                # Simplemente añadimos el punto final de la línea
                puntos_actuales.append((segmento.end.x, segmento.end.y))
            
            elif isinstance(segmento, (QuadraticBezier, CubicBezier, Arc)):
                # Aquí está la magia del Flatten: 
                # Dividimos la curva en 'resolucion' partes y sacamos sus puntos
                for i in range(1, self.resolucion + 1):
                    t = i / self.resolucion
                    punto = segmento.point(t)
                    puntos_actuales.append((punto.x, punto.y))
                    
            elif isinstance(segmento, Close):
                if puntos_actuales:
                    # Conectar el último punto con el primero para cerrar la forma
                    puntos_actuales.append(puntos_actuales[0])
                    poligonos.append(puntos_actuales)
                    puntos_actuales = []

        # Por si el path termina sin un comando Close
        if len(puntos_actuales) > 1:
            poligonos.append(puntos_actuales)

        return poligonos