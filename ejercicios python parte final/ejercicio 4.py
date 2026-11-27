acumulado = 0.0  # Inicializa el ahorro acumulado en cero
meta = 12000.0  # Define la meta fija anual de $12,000

for mes in range(1, 13):  # Recorre los 12 meses del año
    acumulado += float(input(f"Ahorro mes {mes}: "))  # Suma el depósito del mes
    print(f"Acumulado mes {mes}: ${acumulado:.2f}")  # Muestra el progreso mensual

if acumulado >= meta:  # Verifica si se alcanzó o superó la meta
    print(f"Meta superada por ${acumulado - meta:.2f}")  # Calcula el excedente
else:  # Si no se alcanzó la meta
    print(f"Meta no alcanzada; faltaron ${meta - acumulado:.2f}")  # Calcula cuánto faltó

