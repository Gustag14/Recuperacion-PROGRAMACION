# Conjuntos: colecciones sin duplicados y sin orden
frutas_tienda_a = {"manzana", "naranja", "plátano", "uva"}
frutas_tienda_b = {"naranja", "pera", "manzana", "mango"}

print("Tienda A:", frutas_tienda_a)
print("Tienda B:", frutas_tienda_b)

# Operaciones de conjuntos
print("\nUnión:", frutas_tienda_a | frutas_tienda_b)
print("Intersección:", frutas_tienda_a & frutas_tienda_b)
print("Diferencia (A-B):", frutas_tienda_a - frutas_tienda_b)
print("Diferencia simétrica:", frutas_tienda_a ^ frutas_tienda_b)

# Eliminar duplicados de una lista
lista_con_dupls = [1, 2, 3, 2, 4, 3, 5, 1, 6]
sin_duplicados = list(set(lista_con_dupls))
print(f"\nLista original: {lista_con_dupls}")
print(f"Sin duplicados: {sorted(sin_duplicados)}")
