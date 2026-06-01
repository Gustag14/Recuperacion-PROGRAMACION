# Ejercicio final unidad 6 - Gestión de inventario con estructuras de datos
inventario = {}

def agregarProducto(nombre, precio, stock):
    inventario[nombre] = {"precio": precio, "stock": stock}

def mostrarInventario():
    if not inventario:
        print("Inventario vacío")
        return
    print(f"\n{'Producto':<20} {'Precio':>10} {'Stock':>8} {'Valor':>12}")
    print("-" * 55)
    total_valor = 0
    for nombre, datos in sorted(inventario.items()):
        valor = datos['precio'] * datos['stock']
        total_valor += valor
        print(f"{nombre:<20} {datos['precio']:>10.2f}€ {datos['stock']:>8} {valor:>12.2f}€")
    print("-" * 55)
    print(f"{'TOTAL INVENTARIO':>40} {total_valor:>12.2f}€")

agregarProducto("Portátil", 799.99, 12)
agregarProducto("Ratón inalámbrico", 34.99, 45)
agregarProducto("Teclado mecánico", 89.99, 28)
agregarProducto("Monitor 24\"", 249.99, 7)
agregarProducto("Auriculares", 59.99, 33)

mostrarInventario()

# Estadísticas usando las estructuras
precios = [d["precio"] for d in inventario.values()]
categorias = set(inventario.keys())
print(f"\nProductos únicos: {len(categorias)}")
print(f"Precio medio: {sum(precios)/len(precios):.2f}€")
print(f"Precio más alto: {max(precios):.2f}€")
