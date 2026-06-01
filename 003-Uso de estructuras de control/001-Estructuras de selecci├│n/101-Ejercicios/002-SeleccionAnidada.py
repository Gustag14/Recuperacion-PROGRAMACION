# Condicionales anidados
edad = int(input("Introduce tu edad: "))
tiene_dni = input("¿Tienes DNI? (s/n): ").lower() == "s"

if edad >= 18:
    if tiene_dni:
        print("Puedes votar y tienes identificación.")
    else:
        print("Puedes votar pero necesitas renovar tu DNI.")
else:
    print("Aún no tienes edad para votar.")
    print(f"Te faltan {18 - edad} años.")
