# CRUD completo: Create, Read, Update, Delete
import sqlite3

def inicializarDB():
    conn = sqlite3.connect(":memory:")
    conn.row_factory = sqlite3.Row
    conn.execute("""
        CREATE TABLE clientes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            email TEXT UNIQUE,
            saldo REAL DEFAULT 0
        )
    """)
    conn.commit()
    return conn

def crear(conn, nombre, email, saldo=0):
    conn.execute("INSERT INTO clientes (nombre, email, saldo) VALUES (?,?,?)", (nombre, email, saldo))
    conn.commit()
    print(f"  → Cliente '{nombre}' creado.")

def leer(conn):
    cursor = conn.execute("SELECT * FROM clientes")
    return cursor.fetchall()

def actualizar(conn, id_, nuevo_saldo):
    conn.execute("UPDATE clientes SET saldo=? WHERE id=?", (nuevo_saldo, id_))
    conn.commit()
    print(f"  → Cliente id={id_} actualizado.")

def eliminar(conn, id_):
    conn.execute("DELETE FROM clientes WHERE id=?", (id_,))
    conn.commit()
    print(f"  → Cliente id={id_} eliminado.")

conn = inicializarDB()
crear(conn, "Ana García", "ana@email.com", 1500.0)
crear(conn, "Luis López", "luis@email.com", 800.0)
crear(conn, "María Ruiz", "maria@email.com", 2200.0)

print("\nClientes tras insertar:")
for c in leer(conn):
    print(f"  [{c['id']}] {c['nombre']} - {c['saldo']}€")

actualizar(conn, 1, 1750.0)
eliminar(conn, 2)

print("\nClientes finales:")
for c in leer(conn):
    print(f"  [{c['id']}] {c['nombre']} ({c['email']}) - {c['saldo']}€")

conn.close()
