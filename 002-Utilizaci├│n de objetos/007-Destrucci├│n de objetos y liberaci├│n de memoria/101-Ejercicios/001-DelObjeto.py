# Eliminación de objetos y liberación de memoria
x = [1, 2, 3, 4, 5]
print("Lista creada:", x)
print("Existe x:", "x" in dir())

del x  # elimina la referencia al objeto

# Verificar que ya no existe (esto lanzaría NameError si se accede a x)
print("Objeto eliminado con del")

# Python usa garbage collection automático
import gc
gc.collect()
print("Garbage collector ejecutado manualmente")
