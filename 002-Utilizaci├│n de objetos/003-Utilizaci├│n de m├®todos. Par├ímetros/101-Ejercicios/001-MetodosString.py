# Métodos de la clase string con parámetros
frase = "  bienvenido al curso de python  "

# Métodos sin parámetros
print(frase.strip())
print(frase.strip().title())

# Métodos con parámetros
print(frase.strip().replace("python", "programación"))
print(frase.strip().count("o"))
print(frase.strip().find("curso"))

# Método split con parámetro separador
palabras = "uno,dos,tres,cuatro".split(",")
print("Palabras:", palabras)
