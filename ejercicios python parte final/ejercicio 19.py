capacidad = 1000.0  # Capacidad total del tanque en litros
meta = capacidad * 0.95  # Umbral de alerta del 95% (950 litros)
volumen = 0.0  # Volumen actual acumulado en el tanque
descargas = 0  # Contador de descargas recibidas

while volumen < meta:  # Continúa mientras el volumen sea menor al 95%
    litros = float(input("Litros de descarga: "))  # Lee litros ingresados en la descarga
    volumen += litros  # Suma los litros al depósito
    descargas += 1  # Cuenta una descarga más

print(f"Descargas necesarias: {descargas} | Volumen total almacenado: {volumen:.2f} L")  # Reporta descargas y volumen final

