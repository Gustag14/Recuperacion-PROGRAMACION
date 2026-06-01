# Constantes propias de una aplicación
IVA = 0.21
DESCUENTO_SOCIO = 0.10
PRECIO_MINIMO = 0.01
NOMBRE_EMPRESA = "Mi Tienda Online"

precio_base = float(input("Precio base del producto: "))
es_socio = input("¿Es socio? (s/n): ").lower() == "s"

precio_con_iva = precio_base * (1 + IVA)
if es_socio:
    precio_final = precio_con_iva * (1 - DESCUENTO_SOCIO)
else:
    precio_final = precio_con_iva

print(f"\n--- {NOMBRE_EMPRESA} ---")
print(f"Precio base: {precio_base:.2f}€")
print(f"IVA ({IVA*100:.0f}%): {precio_base * IVA:.2f}€")
print(f"Precio final: {precio_final:.2f}€")
