# Funciones como estructuras de salto y organización del código
def calcularAreaRectangulo(base, altura):
    """Calcula el área de un rectángulo."""
    return base * altura

def calcularPerimetroRectangulo(base, altura):
    """Calcula el perímetro de un rectángulo."""
    return 2 * (base + altura)

def mostrarResultados(base, altura):
    """Muestra los resultados de área y perímetro."""
    area = calcularAreaRectangulo(base, altura)
    perimetro = calcularPerimetroRectangulo(base, altura)
    print(f"Base: {base}, Altura: {altura}")
    print(f"Área: {area}")
    print(f"Perímetro: {perimetro}")

base = float(input("Base del rectángulo: "))
altura = float(input("Altura del rectángulo: "))
mostrarResultados(base, altura)
