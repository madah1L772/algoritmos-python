n = int(input("Cantidad de productos: "))  # Lee el número de productos a actualizar
diff_total = 0.0  # Acumula la diferencia total de precios tras el ajuste

for i in range(1, n + 1):  # Procesa cada producto
    p = float(input(f"Precio actual producto {i}: "))  # Lee el precio anterior
    pct = 0.05 if p < 100 else (0.08 if p <= 500 else 0.12)  # Define porcentaje según rango de precio
    nuevo = p * (1 + pct)  # Calcula el precio actualizado
    diff_total += nuevo - p  # Acumula el aumento generado por este producto
    print(f"Producto {i}: anterior ${p:.2f} -> nuevo ${nuevo:.2f}")  # Imprime precio anterior y nuevo

print(f"Diferencia total del ajuste: ${diff_total:.2f}")  # Muestra la diferencia total sumada

