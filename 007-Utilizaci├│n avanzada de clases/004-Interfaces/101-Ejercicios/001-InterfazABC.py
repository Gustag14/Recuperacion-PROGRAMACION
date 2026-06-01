# Interfaces en Python usando ABC (Abstract Base Classes)
from abc import ABC, abstractmethod

class Serializable(ABC):
    @abstractmethod
    def serializar(self):
        pass

    @abstractmethod
    def deserializar(self, datos):
        pass

class Persona(Serializable):
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    def serializar(self):
        return f"{self.nombre},{self.edad}"

    def deserializar(self, datos):
        partes = datos.split(",")
        self.nombre = partes[0]
        self.edad = int(partes[1])
        return self

p = Persona("Ana", 25)
datos_serializados = p.serializar()
print("Serializado:", datos_serializados)

p2 = Persona("", 0)
p2.deserializar(datos_serializados)
print(f"Deserializado: {p2.nombre}, {p2.edad}")
