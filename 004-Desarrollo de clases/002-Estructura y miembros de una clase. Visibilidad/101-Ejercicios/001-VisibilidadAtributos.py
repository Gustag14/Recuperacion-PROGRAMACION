# Visibilidad: público, protegido y privado
class CuentaBancaria:
    def __init__(self):
        self.titular = ""          # público
        self._saldo = 0.0          # protegido (convención)
        self.__pin = "0000"        # privado (name mangling)

    def getSaldo(self):
        return self._saldo

    def setSaldo(self, cantidad):
        if cantidad >= 0:
            self._saldo = cantidad

    def verificarPin(self, pin_introducido):
        return self.__pin == pin_introducido

cuenta = CuentaBancaria()
cuenta.titular = "María"
cuenta.setSaldo(1500.0)

print(f"Titular: {cuenta.titular}")
print(f"Saldo: {cuenta.getSaldo()}€")
print(f"PIN correcto: {cuenta.verificarPin('0000')}")
print(f"PIN incorrecto: {cuenta.verificarPin('1234')}")
