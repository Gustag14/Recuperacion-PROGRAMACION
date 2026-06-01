# Polimorfismo: misma interfaz, distinto comportamiento
class Forma:
    def calcularArea(self):
        raise NotImplementedError("Las subclases deben implementar calcularArea()")

    def describir(self):
        return f"{self.__class__.__name__} con área {self.calcularArea():.2f}"

class Rectangulo(Forma):
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def calcularArea(self):
        return self.base * self.altura

class Circulo(Forma):
    def __init__(self, radio):
        self.radio = radio

    def calcularArea(self):
        import math
        return math.pi * self.radio ** 2

class Triangulo(Forma):
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def calcularArea(self):
        return (self.base * self.altura) / 2

formas = [Rectangulo(5, 3), Circulo(4), Triangulo(6, 4)]
for forma in formas:
    print(forma.describir())

total = sum(f.calcularArea() for f in formas)
print(f"\nÁrea total: {total:.2f}")
