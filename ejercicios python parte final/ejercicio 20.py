n = int(input("Cantidad de facturas: "))  # Lee cuántas facturas se procesarán
penalizaciones = 0.0  # Acumulador del total cobrado por recargos

for i in range(1, n + 1):  # Procesa cada factura
    monto = float(input(f"Monto original factura {i}: "))  # Lee monto base de la factura
    dias = int(input(f"Días de retraso factura {i}: "))  # Lee días de retraso
    recargo = monto * (0.12 if dias > 60 else (0.05 if dias > 30 else 0.0))  # 12% si >60 días, 5% si >30 días, sino 0%
    penalizaciones += recargo  # Suma el recargo al total de penalizaciones
    print(f"Factura {i} corregida: ${monto + recargo:.2f}")  # Muestra el importe final de la factura

print(f"Total acumulado por penalizaciones: ${penalizaciones:.2f}")  # Imprime el total de recargos

