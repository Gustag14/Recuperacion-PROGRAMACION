# Aserciones como herramienta de validación y depuración
def dividir(a, b):
    assert isinstance(a, (int, float)), "a debe ser numérico"
    assert isinstance(b, (int, float)), "b debe ser numérico"
    assert b != 0, "El divisor no puede ser cero"
    return a / b

# Pruebas
casos = [(10, 2), (7, 3.5), (0, 5)]
for a, b in casos:
    try:
        resultado = dividir(a, b)
        print(f"{a} / {b} = {resultado:.4f}")
    except AssertionError as e:
        print(f"Error en {a}/{b}: {e}")
