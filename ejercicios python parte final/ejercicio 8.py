km_total = litros_total = 0.0  # Acumuladores globales de distancia y combustible

for etapa in range(1, 9):  # Recorre las 8 etapas del viaje
    km = float(input(f"Km etapa {etapa}: "))  # Lee kilómetros de la etapa
    litros = float(input(f"Litros etapa {etapa}: "))  # Lee litros consumidos en la etapa
    km_total += km  # Suma al total de kilómetros
    litros_total += litros  # Suma al total de litros
    print(f"Etapa {etapa}: {km / litros:.2f} km/l")  # Calcula y muestra el rendimiento de la etapa

print(f"Total km: {km_total:.1f} | Rendimiento total: {km_total / litros_total:.2f} km/l")  # Muestra distancia y rendimiento global

