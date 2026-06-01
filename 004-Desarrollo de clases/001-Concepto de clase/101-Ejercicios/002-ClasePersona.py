# Clase Persona con atributos y métodos básicos
class Persona:
    nombre = ""
    apellidos = ""
    edad = 0

    def saludar(self):
        print(f"Hola, me llamo {self.nombre} {self.apellidos} y tengo {self.edad} años.")

    def esMayorDeEdad(self):
        return self.edad >= 18

p1 = Persona()
p1.nombre = "Ana"
p1.apellidos = "García López"
p1.edad = 17

p2 = Persona()
p2.nombre = "Luis"
p2.apellidos = "Martínez"
p2.edad = 25

p1.saludar()
p2.saludar()
print(f"{p1.nombre} es mayor de edad: {p1.esMayorDeEdad()}")
print(f"{p2.nombre} es mayor de edad: {p2.esMayorDeEdad()}")
