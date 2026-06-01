# Bucle while - adivina el número
import random

numero_secreto = random.randint(1, 20)
intentos = 0
acertado = False

print("Adivina el número entre 1 y 20")

while not acertado:
    intento = int(input("Tu intento: "))
    intentos += 1
    if intento < numero_secreto:
        print("Demasiado bajo")
    elif intento > numero_secreto:
        print("Demasiado alto")
    else:
        acertado = True

print(f"¡Correcto! Era el {numero_secreto}. Lo lograste en {intentos} intentos.")
