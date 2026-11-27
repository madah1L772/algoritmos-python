saldo = 10000.0  # Deuda inicial de la tarjeta
pago = 1000.0  # Abono fijo mensual
meses = 0  # Contador de meses transcurridos
intereses_totales = 0.0  # Acumulador de intereses pagados

while saldo > 0:  # Repite mientras exista deuda pendiente
    meses += 1  # Avanza un mes
    interes = saldo * 0.02  # Calcula 2% de interés sobre el saldo restante
    intereses_totales += interes  # Acumula el interés del mes
    saldo = max(0.0, saldo + interes - pago)  # Actualiza saldo sin permitir valores negativos

print(f"Liquidada en {meses} meses | Intereses totales: ${intereses_totales:.2f}")  # Muestra plazo y costo de intereses

