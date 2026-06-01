# Composición: una clase contiene instancias de otras clases
class Motor:
    def __init__(self, cilindrada, caballos):
        self.cilindrada = cilindrada
        self.caballos = caballos

    def arrancar(self):
        print(f"Motor {self.cilindrada}cc ({self.caballos}cv) arrancado")

class Rueda:
    def __init__(self, tamaño, marca):
        self.tamaño = tamaño
        self.marca = marca

    def __str__(self):
        return f"Rueda {self.tamaño} {self.marca}"

class Coche:
    def __init__(self, marca, modelo):
        self.marca = marca
        self.modelo = modelo
        self.motor = Motor(1600, 115)  # composición
        self.ruedas = [Rueda(205, "Michelin") for _ in range(4)]

    def arrancar(self):
        print(f"\n{self.marca} {self.modelo}:")
        self.motor.arrancar()
        print(f"Ruedas: {self.ruedas[0]}")

mi_coche = Coche("Seat", "León")
mi_coche.arrancar()
print(f"Caballos: {mi_coche.motor.caballos}")
