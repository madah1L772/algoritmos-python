prestamo = float(input("Monto del préstamo (P): "))  # Lee el capital inicial del préstamo
meses = int(input("Número de meses (M): "))  # Lee el plazo en meses
abono_capital = prestamo / meses  # Calcula el abono constante a capital por mes
saldo = prestamo  # Inicializa el saldo insoluto con el monto total

for mes in range(1, meses + 1):  # Genera una fila por cada mes del plazo
    interes = saldo * 0.015  # Calcula interés mensual del 1.5% sobre saldo insoluto
    cuota = abono_capital + interes  # Calcula cuota total del mes (capital + interés)
    saldo -= abono_capital  # Reduce el saldo insoluto con el abono a capital
    print(f"Mes {mes:2d} | Cuota: ${cuota:8.2f} | Saldo restante: ${max(0.0, saldo):8.2f}")  # Imprime fila de la tabla

