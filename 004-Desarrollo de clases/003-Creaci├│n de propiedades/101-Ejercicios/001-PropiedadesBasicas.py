# Propiedades de instancia en clases
class Rectangulo:
    def __init__(self):
        self.base = 0
        self.altura = 0
        self.color = "blanco"
        self.nombre = "Rectángulo sin nombre"

    def mostrarInfo(self):
        print(f"Nombre: {self.nombre}")
        print(f"Dimensiones: {self.base} x {self.altura}")
        print(f"Color: {self.color}")
        print(f"Área: {self.base * self.altura}")

r1 = Rectangulo()
r1.base = 10
r1.altura = 5
r1.color = "azul"
r1.nombre = "Rectángulo A"

r2 = Rectangulo()
r2.base = 8
r2.altura = 3
r2.nombre = "Rectángulo B"

r1.mostrarInfo()
print()
r2.mostrarInfo()
