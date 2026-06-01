# Introducción a bases de datos con SQLite (incluido en Python)
import sqlite3

# Crear/conectar a una base de datos en memoria
conn = sqlite3.connect(":memory:")
cursor = conn.cursor()

# Crear tabla (DDL)
cursor.execute("""
    CREATE TABLE IF NOT EXISTS personas (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT NOT NULL,
        edad INTEGER,
        email TEXT UNIQUE
    )
""")
conn.commit()
print("Tabla 'personas' creada correctamente.")
print("SQLite versión:", sqlite3.sqlite_version)

# Mostrar estructura de la tabla
cursor.execute("PRAGMA table_info(personas)")
columnas = cursor.fetchall()
print("\nEstructura de la tabla:")
for col in columnas:
    print(f"  [{col[0]}] {col[1]} ({col[2]})")

conn.close()
