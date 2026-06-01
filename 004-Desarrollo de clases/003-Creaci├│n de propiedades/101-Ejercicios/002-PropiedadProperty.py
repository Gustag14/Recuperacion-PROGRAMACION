# Uso del decorador @property para propiedades calculadas
class Circulo:
    def __init__(self):
        self._radio = 0

    @property
    def radio(self):
        return self._radio

    @radio.setter
    def radio(self, valor):
        if valor < 0:
            raise ValueError("El radio no puede ser negativo")
        self._radio = valor

    @property
    def area(self):
        import math
        return math.pi * self._radio ** 2

    @property
    def perimetro(self):
        import math
        return 2 * math.pi * self._radio

c = Circulo()
c.radio = 7
print(f"Radio: {c.radio}")
print(f"Área: {c.area:.4f}")
print(f"Perímetro: {c.perimetro:.4f}")
