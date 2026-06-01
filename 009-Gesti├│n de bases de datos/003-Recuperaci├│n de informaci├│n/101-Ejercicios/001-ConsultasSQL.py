# Consultas SELECT a una base de datos SQLite
import sqlite3

conn = sqlite3.connect(":memory:")
conn.row_factory = sqlite3.Row
cursor = conn.cursor()

# Crear e insertar datos de prueba
cursor.execute("CREATE TABLE productos (id INTEGER PRIMARY KEY, nombre TEXT, precio REAL, categoria TEXT)")
datos = [
    ("Portátil", 799.99, "Informática"),
    ("Ratón", 29.99, "Informática"),
    ("Teclado", 49.99, "Informática"),
    ("Escritorio", 299.99, "Muebles"),
    ("Silla ergonómica", 199.99, "Muebles"),
]
cursor.executemany("INSERT INTO productos (nombre, precio, categoria) VALUES (?,?,?)", datos)
conn.commit()

# SELECT básico
print("=== Todos los productos ===")
cursor.execute("SELECT * FROM productos ORDER BY precio")
for fila in cursor.fetchall():
    print(f"  [{fila['id']}] {fila['nombre']}: {fila['precio']}€ ({fila['categoria']})")

# SELECT con WHERE
print("\n=== Solo Informática ===")
cursor.execute("SELECT nombre, precio FROM productos WHERE categoria=? ORDER BY precio", ("Informática",))
for fila in cursor.fetchall():
    print(f"  {fila['nombre']}: {fila['precio']}€")

# Agregados
cursor.execute("SELECT categoria, COUNT(*) as total, AVG(precio) as media FROM productos GROUP BY categoria")
print("\n=== Por categoría ===")
for fila in cursor.fetchall():
    print(f"  {fila['categoria']}: {fila['total']} productos, media {fila['media']:.2f}€")

conn.close()
