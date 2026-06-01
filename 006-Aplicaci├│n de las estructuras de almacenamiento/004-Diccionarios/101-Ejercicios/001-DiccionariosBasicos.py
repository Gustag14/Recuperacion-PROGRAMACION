# Diccionarios: colecciones de pares clave-valor
persona = {
    "nombre": "Carlos",
    "edad": 28,
    "ciudad": "Sevilla",
    "hobbies": ["leer", "programar", "ciclismo"]
}

print("Nombre:", persona["nombre"])
print("Edad:", persona.get("edad"))
print("Hobbies:", persona["hobbies"])

# Añadir, modificar, eliminar
persona["email"] = "carlos@email.com"
persona["edad"] = 29
del persona["ciudad"]

# Iterar
print("\nDatos actualizados:")
for clave, valor in persona.items():
    print(f"  {clave}: {valor}")

print("\nClaves:", list(persona.keys()))
print("Valores:", list(persona.values()))
