# Crear y lanzar excepciones personalizadas
class ErrorEdadInvalida(Exception):
    """Excepción para edades fuera de rango."""
    pass

def validarEdad(edad):
    if edad < 0:
        raise ErrorEdadInvalida("La edad no puede ser negativa")
    if edad > 150:
        raise ErrorEdadInvalida("La edad no puede superar 150 años")
    return True

try:
    edad = int(input("Introduce tu edad: "))
    validarEdad(edad)
    print(f"Edad válida: {edad} años")
except ErrorEdadInvalida as e:
    print(f"Error de validación: {e}")
except ValueError:
    print("Error: introduce un número entero")
