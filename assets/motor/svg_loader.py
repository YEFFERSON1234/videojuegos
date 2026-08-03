from svgelements import SVG, Path, Shape

class SVGLoader:

    def __init__(self, archivo):
        self.svg = SVG.parse(archivo)
        self.paths = []

        for elemento in self.svg:
            if isinstance(elemento, Shape):
                self.paths.append(elemento)

    def get_paths(self):
        return self.paths