from cercle import Cercle
from rectangle import Rectangle
from triangle import Triangle
from carre import Carre
from color_mixin import CercleCouleur

def main():
    formes = [
        Cercle(3),
        Rectangle(4, 5),
        Triangle(6, 2),
        Carre(4),
        CercleCouleur(5, "rouge")
    ]

    for f in formes:
        print(f)

if __name__ == "__main__":
    main()
