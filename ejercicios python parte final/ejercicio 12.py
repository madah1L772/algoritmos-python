n = int(input("Cantidad de ventas: "))  # Lee cuántas ventas realizó el vendedor
comisiones = mayor_venta = 0.0  # Acumulador de comisiones y mayor venta registrada

for _ in range(n):  # Analiza cada venta
    v = float(input("Monto de venta: "))  # Lee el valor de la venta
    mayor_venta = max(mayor_venta, v)  # Actualiza el monto máximo si aplica
    if v > 1500: comisiones += v * 0.10  # 10% de comisión si supera $1,500
    elif v >= 500: comisiones += v * 0.05  # 5% de comisión entre $500 y $1,500 (menores a $500 no tienen comisión)

print(f"Total comisiones: ${comisiones:.2f} | Mayor venta: ${mayor_venta:.2f}")  # Muestra resultados finales

