# Trabajar con listas de objetos
class Contacto:
    def __init__(self, nombre, telefono, email=""):
        self.nombre = nombre
        self.telefono = telefono
        self.email = email

    def __str__(self):
        return f"{self.nombre} | Tel: {self.telefono} | Email: {self.email}"

agenda = []
agenda.append(Contacto("Ana Martínez", "612345678", "ana@email.com"))
agenda.append(Contacto("Carlos López", "698765432"))
agenda.append(Contacto("Elena Ruiz", "634567890", "elena@email.com"))

print("=== AGENDA ===")
for i, contacto in enumerate(agenda, 1):
    print(f"{i}. {contacto}")

busqueda = input("\nBuscar contacto por nombre: ").lower()
encontrados = [c for c in agenda if busqueda in c.nombre.lower()]
if encontrados:
    for c in encontrados:
        print(f"  Encontrado: {c}")
else:
    print("  No se encontró ningún contacto")
