# Lectura de datos desde teclado con conversión de tipo
nombre = input("Introduce tu nombre: ")
edad = int(input("Introduce tu edad: "))
altura = float(input("Introduce tu altura en metros (ej: 1.75): "))

print("\n--- Datos introducidos ---")
print("Nombre:", nombre)
print("Edad:", edad, "años")
print("Altura:", altura, "m")
print("En 10 años tendrás:", edad + 10, "años")
