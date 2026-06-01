# Concepto de clase: plantilla para crear objetos
class Coche:
    # Esta es la clase (plantilla)
    marca = "Desconocida"
    modelo = "Desconocido"
    año = 2020
    color = "blanco"

    def arrancar(self):
        print(f"{self.marca} {self.modelo} arrancado.")

    def frenar(self):
        print(f"{self.marca} {self.modelo} frenado.")

# Crear instancias (objetos) de la clase
coche1 = Coche()
coche1.marca = "Toyota"
coche1.modelo = "Corolla"
coche1.color = "rojo"

coche2 = Coche()
coche2.marca = "Ford"
coche2.modelo = "Focus"

coche1.arrancar()
coche2.arrancar()
print(f"Coche 1: {coche1.marca} {coche1.modelo} ({coche1.color})")
