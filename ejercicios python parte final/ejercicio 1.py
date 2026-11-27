tarifa = float(input("Tarifa por hora: "))  # Solicita el pago base por hora
sueldo = extras_totales = 0.0  # Inicializa acumuladores de pago y horas extras

for dia in range(1, 7):  # Recorre los 6 días laborales de la semana
    hrs = float(input(f"Horas día {dia}: "))  # Lee las horas trabajadas en el día
    extra = max(0.0, hrs - 8.0)  # Calcula horas extras (si supera 8 horas)
    normales = hrs - extra  # Obtiene las horas normales (máximo 8)
    sueldo += normales * tarifa + extra * tarifa * 2  # Suma pago normal y doble
    extras_totales += extra  # Acumula el total de horas extras de la semana

print(f"Sueldo semanal: ${sueldo:.2f} | Horas extras: {extras_totales:.1f}")  # Muestra resultados finales

