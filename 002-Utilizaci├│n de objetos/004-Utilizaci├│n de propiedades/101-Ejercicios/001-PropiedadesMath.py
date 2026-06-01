# Propiedades (atributos) de objetos predefinidos
import math

# Propiedades del módulo math
print("PI:", math.pi)
print("e (Euler):", math.e)
print("tau (2*PI):", math.tau)
print("Infinito:", math.inf)
print("NaN:", math.nan)

# Usando PI para cálculos
radio = float(input("Radio del círculo: "))
area = math.pi * radio ** 2
perimetro = 2 * math.pi * radio
print(f"Área: {area:.4f}")
print(f"Perímetro: {perimetro:.4f}")
