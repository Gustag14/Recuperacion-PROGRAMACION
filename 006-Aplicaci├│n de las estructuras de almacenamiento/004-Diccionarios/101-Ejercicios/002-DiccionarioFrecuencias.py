# Uso práctico: contar frecuencias de palabras
texto = "el perro come el hueso y el gato bebe agua y come pienso"
palabras = texto.split()

frecuencias = {}
for palabra in palabras:
    frecuencias[palabra] = frecuencias.get(palabra, 0) + 1

# Ordenar por frecuencia
ordenado = sorted(frecuencias.items(), key=lambda x: x[1], reverse=True)
print("Frecuencia de palabras:")
for palabra, freq in ordenado:
    print(f"  '{palabra}': {freq} {'vez' if freq == 1 else 'veces'}")
