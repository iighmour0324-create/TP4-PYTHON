from rectangle import Rectangle

class Carre(Rectangle):
    def __init__(self, cote):
        super().__init__(cote, cote)
