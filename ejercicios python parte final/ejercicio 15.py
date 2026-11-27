gasto_anual = 0.0  # Acumulador del costo de los 6 bimestres

for bim in range(1, 7):  # Recorre los 6 bimestres del año
    kwh = float(input(f"Consumo bimestre {bim} (kWh): "))  # Lee consumo en kWh
    if kwh <= 250:  # Si no supera los 250 kWh
        costo = kwh * 1.5  # Tarifa base de $1.5 por kWh
    else:  # Si supera los 250 kWh
        costo = 250 * 1.5 + (kwh - 250) * 2.8  # Primeros 250 a $1.5 y excedente a $2.8
    gasto_anual += costo  # Suma el bimestre al gasto anual
    print(f"Bimestre {bim}: ${costo:.2f}")  # Muestra importe del bimestre

print(f"Gasto anual total: ${gasto_anual:.2f}")  # Muestra el gasto total del año

