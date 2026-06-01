# Generar tablas de multiplicar con bucles anidados
inicio = int(input("Tabla inicial (ej: 1): "))
fin = int(input("Tabla final (ej: 5): "))

for tabla in range(inicio, fin + 1):
    print(f"\n--- Tabla del {tabla} ---")
    for multiplicador in range(1, 11):
        resultado = tabla * multiplicador
        print(f"  {tabla} x {multiplicador:2d} = {resultado:3d}")
