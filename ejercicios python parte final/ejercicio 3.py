saldo = 2000.0  # Capital inicial de la inversión
n = int(input("Número de años: "))  # Solicita el plazo en años

for anio in range(1, n + 1):  # Itera desde el año 1 hasta el año N
    ganado = saldo * 0.08  # Calcula el 8% de rendimiento del año actual
    saldo += ganado  # Suma el interés ganado al saldo acumulado
    print(f"Año {anio}: ganado ${ganado:.2f} | Saldo: ${saldo:.2f}")  # Reporta el año

print(f"Saldo final acumulado: ${saldo:.2f}")  # Muestra el saldo al terminar el periodo

