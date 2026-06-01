# Constructor con parámetros por defecto
class Producto:
    def __init__(self, nombre, precio, stock=0, categoria="General"):
        self.nombre = nombre
        self.precio = precio
        self.stock = stock
        self.categoria = categoria

    def aplicarDescuento(self, porcentaje):
        self.precio = self.precio * (1 - porcentaje / 100)

    def __str__(self):
        return f"[{self.categoria}] {self.nombre}: {self.precio:.2f}€ (Stock: {self.stock})"

p1 = Producto("Laptop", 899.99, stock=15, categoria="Informática")
p2 = Producto("Ratón", 29.99)  # usa valores por defecto
p3 = Producto("Teclado", 49.99, 30)

p1.aplicarDescuento(10)
print(p1)
print(p2)
print(p3)
