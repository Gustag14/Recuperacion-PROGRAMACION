# ORM simple implementado manualmente (patrón Active Record)
import sqlite3

class BaseDatos:
    _conn = None

    @classmethod
    def conectar(cls, ruta=":memory:"):
        cls._conn = sqlite3.connect(ruta)
        cls._conn.row_factory = sqlite3.Row

    @classmethod
    def ejecutar(cls, sql, params=()):
        return cls._conn.execute(sql, params)

    @classmethod
    def commit(cls):
        cls._conn.commit()

class Libro:
    tabla = "libros"

    def __init__(self, titulo, autor, año, id_=None):
        self.id = id_
        self.titulo = titulo
        self.autor = autor
        self.año = año

    @classmethod
    def crearTabla(cls):
        BaseDatos.ejecutar(f"""
            CREATE TABLE IF NOT EXISTS {cls.tabla} (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                titulo TEXT, autor TEXT, año INTEGER
            )
        """)
        BaseDatos.commit()

    def guardar(self):
        BaseDatos.ejecutar(f"INSERT INTO {self.tabla} (titulo, autor, año) VALUES (?,?,?)",
                           (self.titulo, self.autor, self.año))
        BaseDatos.commit()

    @classmethod
    def todos(cls):
        cursor = BaseDatos.ejecutar(f"SELECT * FROM {cls.tabla}")
        return [cls(r['titulo'], r['autor'], r['año'], r['id']) for r in cursor.fetchall()]

    def __str__(self):
        return f"[{self.id}] '{self.titulo}' de {self.autor} ({self.año})"

BaseDatos.conectar()
Libro.crearTabla()

Libro("El Quijote", "Cervantes", 1605).guardar()
Libro("1984", "George Orwell", 1949).guardar()
Libro("Python Crash Course", "Eric Matthes", 2019).guardar()

print("Biblioteca:")
for libro in Libro.todos():
    print(f"  {libro}")
