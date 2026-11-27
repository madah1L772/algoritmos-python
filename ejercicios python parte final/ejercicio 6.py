n = int(input("Cantidad de paquetes: "))  # Lee cuántos paquetes llegan
sobrepeso = 0  # Contador de paquetes que superan los 15 kg
recargos = peso_total = 0.0  # Acumuladores de recargos y peso total

for i in range(1, n + 1):  # Revisa cada paquete uno por uno
    peso = float(input(f"Peso paquete {i} (kg): "))  # Lee el peso en kg
    peso_total += peso  # Acumula el peso para el promedio general
    if peso > 15:  # Evalúa si excede el límite de 15 kg
        sobrepeso += 1  # Cuenta el paquete con sobrepeso
        recargos += 50.0  # Aplica recargo fijo de $50

promedio = (peso_total / n) if n > 0 else 0.0  # Calcula el peso medio del lote
print(f"Sobrepeso: {sobrepeso} | Recargos: ${recargos:.2f} | Peso medio: {promedio:.2f} kg")  # Muestra resultados

