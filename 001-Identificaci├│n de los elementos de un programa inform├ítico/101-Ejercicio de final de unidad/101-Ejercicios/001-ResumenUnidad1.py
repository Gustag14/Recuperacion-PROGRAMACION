# Ejercicio de final de unidad - Resumen unidad 1
# Combina: variables, tipos de datos, constantes, operadores

DESCUENTO_JOVEN = 0.15   # constante
IVA = 0.21

print("=== Calculadora de Precio Final ===")

nombre = input("Nombre del cliente: ")
edad = int(input("Edad del cliente: "))
precio = float(input("Precio del producto (€): "))

# Operadores y expresiones
precio_iva = precio * (1 + IVA)
es_joven = edad < 30

if es_joven:
    precio_final = precio_iva * (1 - DESCUENTO_JOVEN)
    mensaje_descuento = f"Descuento joven ({DESCUENTO_JOVEN*100:.0f}%) aplicado"
else:
    precio_final = precio_iva
    mensaje_descuento = "Sin descuento adicional"

print(f"\nCliente: {nombre} ({edad} años)")
print(f"Precio sin IVA: {precio:.2f}€")
print(f"IVA: {precio * IVA:.2f}€")
print(f"{mensaje_descuento}")
print(f"PRECIO FINAL: {precio_final:.2f}€")
