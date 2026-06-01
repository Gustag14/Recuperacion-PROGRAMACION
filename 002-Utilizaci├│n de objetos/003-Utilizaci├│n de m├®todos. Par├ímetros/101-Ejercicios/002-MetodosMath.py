# Métodos del módulo math con distintos parámetros
import math

# ceil y floor - redondeo hacia arriba y abajo
numero = 4.7
print("Número:", numero)
print("math.ceil (arriba):", math.ceil(numero))
print("math.floor (abajo):", math.floor(numero))
print("round (estándar):", round(numero))

# pow y sqrt con parámetros
print("math.pow(2, 8):", math.pow(2, 8))
print("math.sqrt(144):", math.sqrt(144))

# Trigonometría
angulo = 45
print(f"Seno de {angulo}°:", math.sin(math.radians(angulo)))
print(f"Coseno de {angulo}°:", math.cos(math.radians(angulo)))
