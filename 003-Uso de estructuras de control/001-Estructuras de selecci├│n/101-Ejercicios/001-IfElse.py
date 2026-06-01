# Estructura if - elif - else
nota = float(input("Introduce tu nota (0-10): "))

if nota >= 9:
    calificacion = "Sobresaliente"
elif nota >= 7:
    calificacion = "Notable"
elif nota >= 6:
    calificacion = "Bien"
elif nota >= 5:
    calificacion = "Aprobado"
else:
    calificacion = "Suspenso"

print(f"Nota: {nota} -> {calificacion}")
