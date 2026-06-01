# List comprehensions - forma compacta de crear listas
cuadrados = [x**2 for x in range(1, 11)]
print("Cuadrados:", cuadrados)

pares = [x for x in range(1, 21) if x % 2 == 0]
print("Pares:", pares)

palabras = ["hola", "mundo", "python", "programación"]
mayusculas = [p.upper() for p in palabras]
print("Mayúsculas:", mayusculas)

# Filtrar y transformar
notas = [4, 7, 3, 9, 5, 8, 2, 6, 10]
aprobados = [n for n in notas if n >= 5]
print("Aprobados:", aprobados)
