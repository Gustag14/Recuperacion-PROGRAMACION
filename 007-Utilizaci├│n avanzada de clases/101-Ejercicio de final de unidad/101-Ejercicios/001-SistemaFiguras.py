# Ejercicio final unidad 7 - Sistema de figuras con POO avanzada
from abc import ABC, abstractmethod
import math

class Figura(ABC):
    def __init__(self, color="blanco"):
        self.color = color

    @abstractmethod
    def calcularArea(self):
        pass

    @abstractmethod
    def calcularPerimetro(self):
        pass

    def __str__(self):
        return (f"{self.__class__.__name__} ({self.color}): "
                f"Área={self.calcularArea():.2f}, Perímetro={self.calcularPerimetro():.2f}")

class Cuadrado(Figura):
    def __init__(self, lado, color="blanco"):
        super().__init__(color)
        self.lado = lado

    def calcularArea(self):
        return self.lado ** 2

    def calcularPerimetro(self):
        return 4 * self.lado

class Circulo(Figura):
    def __init__(self, radio, color="blanco"):
        super().__init__(color)
        self.radio = radio

    def calcularArea(self):
        return math.pi * self.radio ** 2

    def calcularPerimetro(self):
        return 2 * math.pi * self.radio

figuras = [
    Cuadrado(5, "rojo"),
    Cuadrado(3, "azul"),
    Circulo(4, "verde"),
    Circulo(2, "amarillo"),
]

print("=== Catálogo de Figuras ===")
for f in figuras:
    print(f"  {f}")

areas = [f.calcularArea() for f in figuras]
print(f"\nFigura con mayor área: {figuras[areas.index(max(areas))].__class__.__name__}")
print(f"Suma total de áreas: {sum(areas):.2f}")
