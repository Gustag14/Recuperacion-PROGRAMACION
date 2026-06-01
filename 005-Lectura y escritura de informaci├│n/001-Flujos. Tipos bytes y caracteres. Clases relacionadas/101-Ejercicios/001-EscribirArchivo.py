# Escribir y leer un archivo de texto (flujo de caracteres)
ruta = "saludo.txt"

with open(ruta, "w", encoding="utf-8") as archivo:
    archivo.write("Hola desde Python\n")
    archivo.write("Segunda línea\n")
    archivo.write("Tercera línea\n")

print("Archivo escrito. Contenido:")
with open(ruta, "r", encoding="utf-8") as archivo:
    contenido = archivo.read()
    print(contenido)

import os; os.remove(ruta)
