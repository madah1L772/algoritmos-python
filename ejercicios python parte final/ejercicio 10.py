n = int(input("Número de estudiantes: "))  # Lee la cantidad de alumnos
reprobados = aprobados = excelencia = 0  # Contadores por categoría académica
suma = 0.0  # Suma de calificaciones para obtener el promedio

for _ in range(n):  # Evalúa a cada estudiante
    cal = float(input("Calificación final (0-10): "))  # Lee la calificación final
    suma += cal  # Acumula la calificación
    if cal < 6.0: reprobados += 1  # Menor a 6.0 -> Reprobado
    elif cal < 9.0: aprobados += 1  # De 6.0 a 8.9 -> Aprobado
    else: excelencia += 1  # De 9.0 a 10.0 -> Excelencia

prom = (suma / n) if n > 0 else 0.0  # Calcula el promedio general del grupo
print(f"Reprobados: {reprobados} | Aprobados: {aprobados} | Excelencia: {excelencia} | Promedio: {prom:.2f}")  # Muestra estadísticas

