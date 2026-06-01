# Herencia con super() y sobreescritura de métodos
class Vehiculo:
    def __init__(self, marca, modelo, año):
        self.marca = marca
        self.modelo = modelo
        self.año = año

    def describir(self):
        return f"{self.año} {self.marca} {self.modelo}"

    def mover(self):
        print(f"{self.describir()} se está moviendo")

class Coche(Vehiculo):
    def __init__(self, marca, modelo, año, num_puertas=4):
        super().__init__(marca, modelo, año)
        self.num_puertas = num_puertas

    def describir(self):
        return f"{super().describir()} ({self.num_puertas} puertas)"

class Moto(Vehiculo):
    def __init__(self, marca, modelo, año, tipo="naked"):
        super().__init__(marca, modelo, año)
        self.tipo = tipo

    def describir(self):
        return f"{super().describir()} [moto {self.tipo}]"

flota = [
    Coche("Toyota", "Corolla", 2022),
    Coche("Ford", "Fiesta", 2021, 3),
    Moto("Honda", "CB500", 2023, "sport"),
]

for v in flota:
    print(v.describir())
    v.mover()
    print()
