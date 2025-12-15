from cercle import Cercle

class ColorMixin:
    def __init__(self, couleur="blanc"):
        self.couleur = couleur

    def description_couleur(self):
        return f"Couleur : {self.couleur}"


class CercleCouleur(ColorMixin, Cercle):
    def __init__(self, rayon, couleur):
        Cercle.__init__(self, rayon)
        ColorMixin.__init__(self, couleur)

    def __str__(self):
        return f"{super().__str__()} – {self.description_couleur()}"
