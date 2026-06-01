# Métodos estáticos - se llaman sobre la clase, no sobre instancias
# str.maketrans es un ejemplo de método estático
tabla_traduccion = str.maketrans("aeiou", "AEIOU")
texto = "hola mundo en python"
texto_transformado = texto.translate(tabla_traduccion)
print("Original:", texto)
print("Transformado:", texto_transformado)
