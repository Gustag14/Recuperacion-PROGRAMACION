# Operaciones con listas
numeros = [5, 3, 8, 1, 9, 2, 7, 4, 6]

print("Lista original:", numeros)
print("Ordenada:", sorted(numeros))
print("Ordenada descendente:", sorted(numeros, reverse=True))
print("Máximo:", max(numeros))
print("Mínimo:", min(numeros))
print("Suma:", sum(numeros))
print("Media:", sum(numeros) / len(numeros))

# Slicing
print("\nPrimeros 3:", numeros[:3])
print("Últimos 3:", numeros[-3:])
print("Cada 2:", numeros[::2])
print("Invertida:", numeros[::-1])
