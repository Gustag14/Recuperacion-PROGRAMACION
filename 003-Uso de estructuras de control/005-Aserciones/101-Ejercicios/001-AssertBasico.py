# Aserciones para validar suposiciones en el código
def calcularRaizCuadrada(numero):
    assert numero >= 0, f"El número debe ser no negativo, recibido: {numero}"
    import math
    return math.sqrt(numero)

try:
    print(calcularRaizCuadrada(16))   # OK
    print(calcularRaizCuadrada(0))    # OK
    print(calcularRaizCuadrada(-4))   # AssertionError
except AssertionError as e:
    print(f"Aserción fallida: {e}")
