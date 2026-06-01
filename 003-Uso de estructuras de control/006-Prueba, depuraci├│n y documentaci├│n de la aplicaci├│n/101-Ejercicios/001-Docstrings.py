"""
Módulo de utilidades matemáticas.
Contiene funciones documentadas con docstrings.
"""

def calcularMedia(lista_numeros):
    """
    Calcula la media aritmética de una lista de números.

    Args:
        lista_numeros (list): Lista de números enteros o decimales.

    Returns:
        float: La media aritmética.

    Raises:
        ValueError: Si la lista está vacía.

    Example:
        >>> calcularMedia([1, 2, 3, 4, 5])
        3.0
    """
    if not lista_numeros:
        raise ValueError("La lista no puede estar vacía")
    return sum(lista_numeros) / len(lista_numeros)

numeros = [4, 8, 15, 16, 23, 42]
print(f"Lista: {numeros}")
print(f"Media: {calcularMedia(numeros)}")
print("\nDocumentación de la función:")
print(calcularMedia.__doc__)
