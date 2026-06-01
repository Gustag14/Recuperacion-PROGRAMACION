# Ejercicio final unidad 3 - Mini calculadora con menú
def sumar(a, b):
    return a + b

def restar(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    assert b != 0, "División por cero"
    return a / b

def mostrarMenu():
    print("\n=== CALCULADORA ===")
    print("1. Sumar")
    print("2. Restar")
    print("3. Multiplicar")
    print("4. Dividir")
    print("0. Salir")

while True:
    mostrarMenu()
    opcion = input("Elige una opción: ")

    if opcion == "0":
        print("Calculadora cerrada.")
        break

    if opcion not in ["1", "2", "3", "4"]:
        print("Opción no válida")
        continue

    try:
        a = float(input("Primer número: "))
        b = float(input("Segundo número: "))

        match opcion:
            case "1": print(f"Resultado: {sumar(a, b)}")
            case "2": print(f"Resultado: {restar(a, b)}")
            case "3": print(f"Resultado: {multiplicar(a, b)}")
            case "4": print(f"Resultado: {dividir(a, b):.4f}")
    except ValueError:
        print("Error: introduce números válidos")
    except AssertionError as e:
        print(f"Error: {e}")
