# Leer y escribir ficheros CSV (registros separados por coma)
import csv

registros = [
    ["nombre", "edad", "ciudad"],
    ["Ana", "25", "Madrid"],
    ["Luis", "30", "Barcelona"],
    ["María", "22", "Valencia"],
]

# Escribir CSV
with open("datos.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerows(registros)

# Leer CSV
print("Contenido del CSV:")
with open("datos.csv", "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for fila in reader:
        print(f"  {fila['nombre']}, {fila['edad']} años, {fila['ciudad']}")

import os; os.remove("datos.csv")
