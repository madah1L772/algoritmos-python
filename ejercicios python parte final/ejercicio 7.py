temps = [float(input(f"Temp. máxima día {d}: ")) for d in range(1, 31)]  # Guarda las 30 temperaturas máximas en una lista
print(f"Más alta: {max(temps):.1f}° | Más baja: {min(temps):.1f}° | Promedio: {sum(temps)/len(temps):.2f}°")  # Calcula y muestra máxima, mínima y promedio

