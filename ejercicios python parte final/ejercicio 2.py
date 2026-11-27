n = int(input("Cantidad de ventas: "))  # Lee cuántas ventas se procesarán
c1 = c2 = c3 = 0  # Contadores de ventas por categoría
m1 = m2 = m3 = 0.0  # Montos acumulados por categoría

for _ in range(n):  # Repite el proceso para cada una de las N ventas
    v = float(input("Monto de venta: "))  # Lee el monto de la venta actual
    if v <= 300:  # Categoría 1: menor o igual a $300
        c1 += 1; m1 += v  # Incrementa contador y acumula monto
    elif v <= 800:  # Categoría 2: entre $301 y $800
        c2 += 1; m2 += v  # Incrementa contador y acumula monto
    else:  # Categoría 3: mayor a $800
        c3 += 1; m3 += v  # Incrementa contador y acumula monto

print(f"<=300: {c1} (${m1:.2f}) | 301-800: {c2} (${m2:.2f}) | >800: {c3} (${m3:.2f})")  # Resumen por rango
print(f"Total general: ${m1 + m2 + m3:.2f}")  # Suma total de todas las ventas

