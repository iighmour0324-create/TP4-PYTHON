from chien import Chien
from chat import Chat
from vache import Vache
from robot import Robot

def faire_parler(objet):
    print(objet.parler())

def main():
    animaux = [
        Chien(),
        Chat(),
        Vache(),
        Robot(),   # démonstration duck typing
        Chien()
    ]

    for a in animaux:
        faire_parler(a)

if __name__ == "__main__":
    main()
