# Herencia: clase hija hereda de clase padre
class Animal:
    def __init__(self, nombre, especie):
        self.nombre = nombre
        self.especie = especie

    def comer(self):
        print(f"{self.nombre} está comiendo")

    def dormir(self):
        print(f"{self.nombre} está durmiendo")

    def __str__(self):
        return f"{self.nombre} ({self.especie})"

class Perro(Animal):
    def __init__(self, nombre, raza):
        super().__init__(nombre, "Canis lupus familiaris")
        self.raza = raza

    def ladrar(self):
        print(f"{self.nombre} dice: ¡Guau!")

    def __str__(self):
        return f"{super().__str__()} - Raza: {self.raza}"

class Gato(Animal):
    def __init__(self, nombre, es_domestico=True):
        super().__init__(nombre, "Felis catus")
        self.es_domestico = es_domestico

    def maullar(self):
        print(f"{self.nombre} dice: ¡Miau!")

perro = Perro("Rex", "Pastor Alemán")
gato = Gato("Luna")

print(perro)
perro.comer()
perro.ladrar()

print(gato)
gato.dormir()
gato.maullar()
