# Instanciar objetos lista y trabajar con sus métodos
mi_lista = list()          # instanciar explícitamente
mi_lista.append("manzana")
mi_lista.append("naranja")
mi_lista.append("plátano")

print("Lista:", mi_lista)
print("Número de elementos:", len(mi_lista))
print("Primer elemento:", mi_lista[0])

mi_lista.sort()
print("Lista ordenada:", mi_lista)

mi_lista.remove("naranja")
print("Después de eliminar naranja:", mi_lista)
