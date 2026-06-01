# Matrices (listas de listas) - simulando arrays 2D
filas = 3
columnas = 4

# Crear una matriz vacía
matriz = [[0] * columnas for _ in range(filas)]

# Rellenar con valores
for i in range(filas):
    for j in range(columnas):
        matriz[i][j] = i * columnas + j + 1

# Mostrar la matriz
print("Matriz:")
for fila in matriz:
    print("  ", fila)

# Acceder a elemento
print(f"\nElemento [1][2]: {matriz[1][2]}")
print(f"Segunda fila: {matriz[1]}")
