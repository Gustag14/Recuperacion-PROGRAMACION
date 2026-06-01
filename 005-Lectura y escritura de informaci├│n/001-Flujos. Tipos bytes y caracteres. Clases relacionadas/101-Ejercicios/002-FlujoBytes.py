# Flujos de bytes vs flujos de texto
texto = "Hola Mundo ñáéíóú"

# Flujo de texto
with open("texto.txt", "w", encoding="utf-8") as f:
    f.write(texto)

# Flujo de bytes
with open("bytes.bin", "wb") as f:
    f.write(texto.encode("utf-8"))

# Leer como texto
with open("texto.txt", "r", encoding="utf-8") as f:
    print("Como texto:", f.read())

# Leer como bytes
with open("bytes.bin", "rb") as f:
    data = f.read()
    print("Como bytes:", data)
    print("Decodificado:", data.decode("utf-8"))

import os
os.remove("texto.txt")
os.remove("bytes.bin")
