# Tuplas: colecciones inmutables y ordenadas
coordenadas = (40.4168, -3.7038)  # latitud, longitud de Madrid
print("Coordenadas:", coordenadas)
print("Latitud:", coordenadas[0])
print("Longitud:", coordenadas[1])

# Desempaquetado de tuplas
lat, lon = coordenadas
print(f"Lat: {lat}, Lon: {lon}")

# Tuplas como valores de retorno
def minMax(lista):
    return min(lista), max(lista)

datos = [15, 3, 8, 22, 1, 9]
minimo, maximo = minMax(datos)
print(f"\nMín: {minimo}, Máx: {maximo}")

# Iterar tuplas
colores = ("rojo", "verde", "azul", "amarillo")
for i, color in enumerate(colores):
    print(f"  {i}: {color}")
