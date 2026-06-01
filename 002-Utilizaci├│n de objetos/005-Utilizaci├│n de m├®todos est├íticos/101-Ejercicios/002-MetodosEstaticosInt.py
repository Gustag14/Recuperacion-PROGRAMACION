# int.from_bytes es un método estático
bytes_datos = b'\x00\x10'
numero = int.from_bytes(bytes_datos, byteorder='big')
print("Bytes a entero:", numero)

# Métodos estáticos del módulo random
import random
numero_aleatorio = random.randint(1, 100)
print("Número aleatorio entre 1 y 100:", numero_aleatorio)

elementos = ["rojo", "verde", "azul", "amarillo"]
elegido = random.choice(elementos)
print("Elemento aleatorio:", elegido)
