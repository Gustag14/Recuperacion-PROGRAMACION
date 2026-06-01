# Métodos de instancia (los más comunes)
class Calculadora:
    def __init__(self):
        self.historial = []

    def sumar(self, a, b):
        resultado = a + b
        self.historial.append(f"{a} + {b} = {resultado}")
        return resultado

    def multiplicar(self, a, b):
        resultado = a * b
        self.historial.append(f"{a} * {b} = {resultado}")
        return resultado

    def mostrarHistorial(self):
        print("Historial de operaciones:")
        for op in self.historial:
            print(f"  {op}")

calc = Calculadora()
print(calc.sumar(3, 4))
print(calc.sumar(10, 20))
print(calc.multiplicar(5, 6))
calc.mostrarHistorial()
