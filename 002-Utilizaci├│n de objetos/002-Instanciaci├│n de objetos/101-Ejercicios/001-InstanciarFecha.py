# Instanciar objetos de clases predefinidas
from datetime import datetime, date

# Crear instancias de objetos
ahora = datetime.now()
hoy = date.today()

print("Fecha y hora actual:", ahora)
print("Solo la fecha:", hoy)
print("Año:", ahora.year)
print("Mes:", ahora.month)
print("Día:", ahora.day)
print("Hora:", ahora.hour)
print("Minuto:", ahora.minute)
