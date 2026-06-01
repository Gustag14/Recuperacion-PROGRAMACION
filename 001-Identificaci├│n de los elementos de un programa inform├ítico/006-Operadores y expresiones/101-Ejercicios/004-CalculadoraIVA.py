# Calculadora de IVA - expresiones aritméticas aplicadas
IVA = 0.21

base_imponible = float(input("Introduce la base imponible: "))
importe_iva = base_imponible * IVA
total_factura = base_imponible + importe_iva

print("\n--- FACTURA ---")
print(f"Base imponible: {base_imponible:.2f}€")
print(f"IVA (21%):      {importe_iva:.2f}€")
print(f"Total:          {total_factura:.2f}€")
