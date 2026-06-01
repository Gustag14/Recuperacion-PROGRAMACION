# Estructura match (switch) - Python 3.10+
dia = int(input("Introduce el número del día (1-7): "))

match dia:
    case 1:
        nombre_dia = "Lunes"
    case 2:
        nombre_dia = "Martes"
    case 3:
        nombre_dia = "Miércoles"
    case 4:
        nombre_dia = "Jueves"
    case 5:
        nombre_dia = "Viernes"
    case 6:
        nombre_dia = "Sábado"
    case 7:
        nombre_dia = "Domingo"
    case _:
        nombre_dia = "Día inválido"

print(f"El día {dia} es {nombre_dia}")
