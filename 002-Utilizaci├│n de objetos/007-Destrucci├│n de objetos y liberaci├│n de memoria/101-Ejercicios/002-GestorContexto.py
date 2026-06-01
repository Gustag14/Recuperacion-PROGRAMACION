# Uso de with (context manager) para liberar recursos automáticamente
# Ejemplo con archivo - se cierra automáticamente al salir del bloque with
import tempfile
import os

# Crear un archivo temporal para el ejemplo
ruta_archivo = "archivo_temporal.txt"

with open(ruta_archivo, "w") as archivo:
    archivo.write("Línea 1\n")
    archivo.write("Línea 2\n")
    print("Archivo abierto y escrito")

print("Archivo cerrado automáticamente (liberado el recurso)")

# Leer y limpiar
with open(ruta_archivo, "r") as archivo:
    contenido = archivo.read()
    print("Contenido:", contenido)

os.remove(ruta_archivo)
print("Archivo eliminado")
