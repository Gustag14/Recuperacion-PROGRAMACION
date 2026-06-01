# Herencia múltiple y MRO (Method Resolution Order)
class Volador:
    def mover(self):
        return "volando"
    def describir(self):
        return "puede volar"

class Nadador:
    def mover(self):
        return "nadando"
    def describir(self):
        return "puede nadar"

class Pato(Volador, Nadador):
    def __init__(self, nombre):
        self.nombre = nombre

    def hablar(self):
        return "¡Cuac!"

    def describir(self):
        return f"{self.nombre}: {Volador.describir(self)} y {Nadador.describir(self)}"

donald = Pato("Donald")
print(donald.describir())
print(f"Se mueve: {donald.mover()}")  # usa Volador por MRO
print(f"Dice: {donald.hablar()}")
print(f"MRO: {[c.__name__ for c in Pato.__mro__]}")
