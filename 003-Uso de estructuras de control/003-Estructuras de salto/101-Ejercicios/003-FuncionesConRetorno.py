# Funciones con diferentes tipos de retorno
def esPar(numero):
    return numero % 2 == 0

def obtenerCategoria(edad):
    if edad < 13:
        return "niño"
    elif edad < 18:
        return "adolescente"
    elif edad < 65:
        return "adulto"
    else:
        return "senior"

def calcularDescuento(precio, porcentaje):
    descuento = precio * (porcentaje / 100)
    precio_final = precio - descuento
    return precio_final, descuento  # retorna múltiples valores

numero = int(input("Introduce un número: "))
print(f"{numero} es par: {esPar(numero)}")

edad = int(input("Introduce una edad: "))
print(f"Categoría: {obtenerCategoria(edad)}")

precio = float(input("Precio del producto: "))
final, desc = calcularDescuento(precio, 20)
print(f"Con 20% de descuento: {final:.2f}€ (ahorro: {desc:.2f}€)")
