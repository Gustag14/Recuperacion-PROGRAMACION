# El constructor Decimal ofrece precisión decimal exacta
from decimal import Decimal

# Constructor con string (más preciso)
precio1 = Decimal("19.99")
precio2 = Decimal("5.01")
total = precio1 + precio2

print("Precio 1:", precio1)
print("Precio 2:", precio2)
print("Total:", total)
print("Total con float (impreciso):", 19.99 + 5.01)
