# Operadores lógicos: and, or, not
edad = 22
tiene_carnet = True

puede_conducir = edad >= 18 and tiene_carnet
print("¿Puede conducir?", puede_conducir)

es_menor = edad < 18
print("¿Es menor?", es_menor)
print("¿No es menor?", not es_menor)

tiene_descuento = edad < 25 or edad >= 65
print("¿Tiene descuento?", tiene_descuento)
