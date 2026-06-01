# Ejercicio final unidad 2 - Uso de objetos predefinidos
# Agenda que calcula días hasta fechas importantes
from datetime import date
import math

hoy = date.today()

print("=== Calculadora de Fechas ===")
print(f"Hoy es: {hoy}")

# Construir objetos date con el constructor
navidad = date(hoy.year, 12, 25)
if navidad < hoy:
    navidad = date(hoy.year + 1, 12, 25)

fin_anio = date(hoy.year, 12, 31)
if fin_anio < hoy:
    fin_anio = date(hoy.year + 1, 12, 31)

dias_navidad = (navidad - hoy).days
dias_fin_anio = (fin_anio - hoy).days

print(f"\nDías hasta Navidad ({navidad}): {dias_navidad}")
print(f"Días hasta fin de año ({fin_anio}): {dias_fin_anio}")

# Usar métodos del módulo math
print(f"\nRaíz cuadrada de días hasta Navidad: {math.sqrt(dias_navidad):.2f}")
print(f"Semanas hasta Navidad: {math.floor(dias_navidad / 7)}")
