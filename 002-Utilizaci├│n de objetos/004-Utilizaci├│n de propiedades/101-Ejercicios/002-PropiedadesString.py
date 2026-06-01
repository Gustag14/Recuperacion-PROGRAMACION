# Propiedades de objetos string
texto = "Python es genial"

# Propiedades accesibles
print("Longitud (len):", len(texto))
print("Es alfabético:", texto.replace(" ", "").isalpha())
print("Empieza con 'Python':", texto.startswith("Python"))
print("Termina con 'genial':", texto.endswith("genial"))
print("Está en mayúsculas:", texto.isupper())
print("Está en minúsculas:", texto.islower())
