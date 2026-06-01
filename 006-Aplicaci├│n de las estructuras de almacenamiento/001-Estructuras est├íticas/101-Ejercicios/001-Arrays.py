# Estructuras estáticas: arrays con el módulo array
import array

# array de enteros (tipo 'i')
numeros = array.array('i', [10, 20, 30, 40, 50])
print("Array:", list(numeros))
print("Longitud:", len(numeros))
print("Elemento 2:", numeros[2])

# Recorrer
print("Elementos:")
for n in numeros:
    print(f"  {n}")

# array de flotantes
decimales = array.array('f', [1.1, 2.2, 3.3, 4.4])
print("\nArray de flotantes:", list(decimales))
