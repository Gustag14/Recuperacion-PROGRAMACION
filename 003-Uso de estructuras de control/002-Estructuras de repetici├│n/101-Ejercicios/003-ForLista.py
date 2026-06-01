# Iterar sobre colecciones con for
frutas = ["manzana", "naranja", "plátano", "uva", "pera"]

print("Frutas disponibles:")
for i, fruta in enumerate(frutas, start=1):
    print(f"  {i}. {fruta.capitalize()}")

print(f"\nTotal de frutas: {len(frutas)}")

# Buscar fruta
busqueda = input("\n¿Qué fruta buscas? ").lower()
if busqueda in frutas:
    print(f"{busqueda.capitalize()} está disponible.")
else:
    print(f"{busqueda.capitalize()} no está en la lista.")
