# try - except - else - finally completo
def leerEntero(mensaje):
    try:
        valor = int(input(mensaje))
    except ValueError:
        print("  Error: no es un número entero válido")
        return None
    else:
        print("  Número leído correctamente")
        return valor
    finally:
        print("  (bloque finally siempre se ejecuta)")

numero = leerEntero("Introduce un número entero: ")
if numero is not None:
    print(f"El doble de {numero} es {numero * 2}")
