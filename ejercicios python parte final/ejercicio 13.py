turnos = {"Mañana": 0, "Tarde": 0, "Noche": 0}  # Diccionario para acumular piezas por turno

for dia in range(1, 8):  # Recorre los 7 días de la semana
    for t in turnos:  # Recorre los 3 turnos en cada día
        turnos[t] += int(input(f"Día {dia} - Piezas turno {t}: "))  # Suma piezas al turno correspondiente

mejor = max(turnos, key=turnos.get)  # Identifica el turno con mayor producción acumulada
for t, total in turnos.items():  # Recorre cada turno para imprimir su total
    print(f"Turno {t}: {total} piezas")  # Muestra total semanal del turno
print(f"Turno más productivo: {mejor}")  # Indica el turno ganador

