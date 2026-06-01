# Clases abstractas con ABC
from abc import ABC, abstractmethod

class Animal(ABC):
    def __init__(self, nombre):
        self.nombre = nombre

    @abstractmethod
    def hacerSonido(self):
        pass

    @abstractmethod
    def moverse(self):
        pass

    def dormir(self):  # método concreto en clase abstracta
        print(f"{self.nombre} está durmiendo")

class Perro(Animal):
    def hacerSonido(self):
        return "¡Guau!"

    def moverse(self):
        return "corriendo"

class Pajaro(Animal):
    def hacerSonido(self):
        return "¡Pío!"

    def moverse(self):
        return "volando"

animales = [Perro("Rex"), Pajaro("Tweety")]
for a in animales:
    print(f"{a.nombre}: '{a.hacerSonido()}' ({a.moverse()})")
    a.dormir()
    print()
