# Control básico de excepciones con try-except
try:
    numerador = int(input("Numerador: "))
    denominador = int(input("Denominador: "))
    resultado = numerador / denominador
    print(f"Resultado: {resultado}")
except ValueError:
    print("Error: debes introducir números enteros")
except ZeroDivisionError:
    print("Error: no se puede dividir por cero")
