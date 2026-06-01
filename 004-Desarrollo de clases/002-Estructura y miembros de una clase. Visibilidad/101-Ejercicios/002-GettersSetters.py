# Getters y setters para controlar el acceso a atributos
class Temperatura:
    def __init__(self):
        self.__celsius = 0.0

    def getCelsius(self):
        return self.__celsius

    def setCelsius(self, valor):
        if valor < -273.15:
            raise ValueError("La temperatura no puede ser menor que el cero absoluto")
        self.__celsius = valor

    def getFahrenheit(self):
        return self.__celsius * 9/5 + 32

    def getKelvin(self):
        return self.__celsius + 273.15

t = Temperatura()
t.setCelsius(25)
print(f"Celsius: {t.getCelsius()}°C")
print(f"Fahrenheit: {t.getFahrenheit()}°F")
print(f"Kelvin: {t.getKelvin()}K")
