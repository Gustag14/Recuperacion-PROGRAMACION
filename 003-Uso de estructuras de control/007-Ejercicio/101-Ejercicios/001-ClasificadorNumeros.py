# Ejercicio que combina selección, repetición y funciones
def clasificarNumero(n):
    """Clasifica un número como positivo/negativo/cero y par/impar."""
    if n > 0:
        signo = "positivo"
    elif n < 0:
        signo = "negativo"
    else:
        return "cero"
    paridad = "par" if n % 2 == 0 else "impar"
    return f"{signo} y {paridad}"

print("Clasificador de números (escribe 'fin' para salir)")
while True:
    entrada = input("Introduce un número: ")
    if entrada.lower() == "fin":
        print("¡Hasta luego!")
        break
    try:
        numero = int(entrada)
        print(f"  -> {numero} es {clasificarNumero(numero)}")
    except ValueError:
        print("  -> Eso no es un número entero")
