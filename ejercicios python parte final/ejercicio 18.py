en_limite = infractores = multa_grave = 0  # Contadores de vehículos y tipos de infracción

for i in range(1, 13):  # Revisa los 12 vehículos registrados por el radar
    vel = float(input(f"Velocidad vehículo {i} (km/h): "))  # Lee velocidad en km/h
    if vel <= 90:  # Velocidad permitida hasta 90 km/h
        en_limite += 1  # Incrementa vehículos dentro del límite
    else:  # Velocidad superior a 90 km/h
        infractores += 1  # Incrementa infractores
        if vel > 110:  # Evalúa si supera los 110 km/h
            multa_grave += 1  # Incrementa multas graves

print(f"En límite (<=90): {en_limite} | Infractores (>90): {infractores} | Multa grave (>110): {multa_grave}")  # Muestra resumen

