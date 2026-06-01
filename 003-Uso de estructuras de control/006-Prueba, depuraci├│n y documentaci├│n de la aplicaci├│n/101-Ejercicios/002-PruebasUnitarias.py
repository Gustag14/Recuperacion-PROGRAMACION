# Pruebas básicas con assert para verificar funciones
def esPrimo(n):
    """Verifica si un número es primo."""
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

# Pruebas unitarias manuales
def ejecutarPruebas():
    assert esPrimo(2) == True, "2 debería ser primo"
    assert esPrimo(3) == True, "3 debería ser primo"
    assert esPrimo(4) == False, "4 no debería ser primo"
    assert esPrimo(1) == False, "1 no es primo"
    assert esPrimo(97) == True, "97 debería ser primo"
    print("Todas las pruebas pasaron correctamente ✓")

ejecutarPruebas()

# Usar la función
for n in range(1, 20):
    if esPrimo(n):
        print(f"{n} es primo")
