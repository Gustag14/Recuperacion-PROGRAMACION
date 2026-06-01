# Establecer conexión con SQLite
import sqlite3

def crearConexion(ruta_db):
    """Crea y devuelve una conexión a la base de datos."""
    try:
        conn = sqlite3.connect(ruta_db)
        conn.row_factory = sqlite3.Row  # acceso por nombre de columna
        print(f"Conexión establecida con '{ruta_db}'")
        return conn
    except sqlite3.Error as e:
        print(f"Error al conectar: {e}")
        return None

def cerrarConexion(conn):
    if conn:
        conn.close()
        print("Conexión cerrada.")

conn = crearConexion(":memory:")

if conn:
    cursor = conn.cursor()
    cursor.execute("SELECT sqlite_version() AS version")
    fila = cursor.fetchone()
    print(f"Versión SQLite: {fila['version']}")
    cerrarConexion(conn)
