# Constructor __init__ para inicializar objetos
class Estudiante:
    def __init__(self, nombre, apellido, edad):
        self.nombre = nombre
        self.apellido = apellido
        self.edad = edad
        self.notas = []  # lista vacía inicializada en el constructor

    def agregarNota(self, nota):
        self.notas.append(nota)

    def calcularMedia(self):
        if not self.notas:
            return 0
        return sum(self.notas) / len(self.notas)

    def __str__(self):
        return f"{self.nombre} {self.apellido} ({self.edad} años) - Media: {self.calcularMedia():.2f}"

e1 = Estudiante("Laura", "Sánchez", 20)
e1.agregarNota(8.5)
e1.agregarNota(7.0)
e1.agregarNota(9.0)

e2 = Estudiante("Pablo", "Ruiz", 22)
e2.agregarNota(6.0)
e2.agregarNota(5.5)

print(e1)
print(e2)
