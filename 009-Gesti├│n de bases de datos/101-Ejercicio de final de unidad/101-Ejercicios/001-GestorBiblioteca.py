# Ejercicio final unidad 9 - Gestor de biblioteca con SQLite
import sqlite3

conn = sqlite3.connect(":memory:")
conn.row_factory = sqlite3.Row

# Crear esquema
conn.executescript("""
    CREATE TABLE autores (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT NOT NULL
    );
    CREATE TABLE libros (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        titulo TEXT NOT NULL,
        autor_id INTEGER REFERENCES autores(id),
        año INTEGER,
        disponible INTEGER DEFAULT 1
    );
""")

# Insertar datos
conn.executemany("INSERT INTO autores (nombre) VALUES (?)", [
    ("J.K. Rowling",), ("Isaac Asimov",), ("Gabriel García Márquez",)
])
conn.executemany("INSERT INTO libros (titulo, autor_id, año) VALUES (?,?,?)", [
    ("Harry Potter y la piedra filosofal", 1, 1997),
    ("Harry Potter y la cámara secreta", 1, 1998),
    ("Fundación", 2, 1951),
    ("Yo, Robot", 2, 1950),
    ("Cien años de soledad", 3, 1967),
])
conn.commit()

# Consulta con JOIN
print("=== Catálogo de Biblioteca ===")
cursor = conn.execute("""
    SELECT l.id, l.titulo, a.nombre as autor, l.año,
           CASE l.disponible WHEN 1 THEN 'Disponible' ELSE 'Prestado' END as estado
    FROM libros l JOIN autores a ON l.autor_id = a.id
    ORDER BY a.nombre, l.año
""")
for libro in cursor:
    print(f"  [{libro['id']}] {libro['titulo']} - {libro['autor']} ({libro['año']}) [{libro['estado']}]")

# Prestar un libro
conn.execute("UPDATE libros SET disponible=0 WHERE id=1")
conn.commit()

cursor = conn.execute("SELECT COUNT(*) as total, SUM(disponible) as disponibles FROM libros")
stats = cursor.fetchone()
print(f"\nTotal libros: {stats['total']}, Disponibles: {stats['disponibles']}")

conn.close()
