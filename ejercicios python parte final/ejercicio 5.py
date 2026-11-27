n = int(input("Cantidad de artículos: "))  # Número total de artículos en el lote
elec = ropa = alim = 0  # Contadores para cada categoría de producto

for _ in range(n):  # Procesa cada artículo del lote
    tipo = int(input("Tipo (1=Electrónica, 2=Ropa, 3=Alimentos): "))  # Lee código de tipo
    if tipo == 1: elec += 1  # Suma a Electrónica
    elif tipo == 2: ropa += 1  # Suma a Ropa
    elif tipo == 3: alim += 1  # Suma a Alimentos

pct = lambda c: (c / n * 100) if n > 0 else 0.0  # Función auxiliar para porcentaje seguro
print(f"Electrónica: {elec} ({pct(elec):.1f}%) | Ropa: {ropa} ({pct(ropa):.1f}%) | Alimentos: {alim} ({pct(alim):.1f}%)")  # Imprime conteos y porcentajes

