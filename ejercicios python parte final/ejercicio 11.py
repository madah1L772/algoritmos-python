n = int(input("Número de participantes: "))  # Lee el total de encuestados
ninos = adol = adultos = mayores = 0  # Contadores para cada rango etario

for _ in range(n):  # Procesa la edad de cada persona
    edad = int(input("Edad: "))  # Lee la edad ingresada
    if edad <= 12: ninos += 1  # Rango 0-12 años
    elif edad <= 17: adol += 1  # Rango 13-17 años
    elif edad <= 59: adultos += 1  # Rango 18-59 años
    else: mayores += 1  # Rango de 60 años o más

print(f"Niños (0-12): {ninos} | Adolescentes (13-17): {adol} | Adultos (18-59): {adultos} | Adultos mayores (60+): {mayores}")  # Imprime totales por grupo

