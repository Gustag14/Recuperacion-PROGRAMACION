# break y continue en bucles
print("Números pares hasta encontrar uno > 14:")
for numero in range(2, 30, 2):
    if numero > 14:
        print(f"  Se detiene al llegar a {numero}")
        break
    print(f"  {numero}")

print("\nNúmeros del 1 al 10 saltando los múltiplos de 3:")
for numero in range(1, 11):
    if numero % 3 == 0:
        continue
    print(f"  {numero}", end=" ")
print()
