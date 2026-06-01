# Los constructores crean instancias (objetos) de una clase
from datetime import datetime, date

# Usando el constructor de date con parámetros (año, mes, día)
cumpleanos = date(1990, 6, 15)
print("Cumpleaños:", cumpleanos)

# Constructor de datetime
reunion = datetime(2025, 12, 31, 10, 30, 0)
print("Reunión:", reunion)

# Calcular diferencia usando los objetos
hoy = date.today()
diferencia = hoy - cumpleanos
print("Días vividos:", diferencia.days)
