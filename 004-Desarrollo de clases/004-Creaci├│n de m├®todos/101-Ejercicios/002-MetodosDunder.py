# Métodos especiales (dunder methods)
class Vector2D:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __str__(self):
        return f"Vector({self.x}, {self.y})"

    def __add__(self, otro):
        return Vector2D(self.x + otro.x, self.y + otro.y)

    def __mul__(self, escalar):
        return Vector2D(self.x * escalar, self.y * escalar)

    def magnitud(self):
        import math
        return math.sqrt(self.x**2 + self.y**2)

v1 = Vector2D(3, 4)
v2 = Vector2D(1, 2)

print(v1)
print(v2)
print(f"Suma: {v1 + v2}")
print(f"Escalar x3: {v1 * 3}")
print(f"Magnitud de v1: {v1.magnitud()}")
