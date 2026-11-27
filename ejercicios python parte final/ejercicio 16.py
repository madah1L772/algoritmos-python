saldo = float(input("Saldo disponible (N): "))  # Lee saldo inicial disponible
clave_correcta = input("Configure su clave: ")  # Define la clave de acceso del usuario
intentos = 3  # Límite máximo de intentos fallidos

while intentos > 0:  # Permite operar mientras queden intentos
    clave = input("Ingrese su clave: ")  # Solicita clave para validar
    monto = float(input("Monto a retirar: "))  # Solicita cantidad a retirar
    if clave != clave_correcta or monto > saldo:  # Valida clave incorrecta o saldo insuficiente
        intentos -= 1  # Descuenta un intento fallido
        print(f"Operación rechazada. Intentos restantes: {intentos}")  # Informa rechazo e intentos restantes
    else:  # Si la clave y el saldo son válidos
        saldo -= monto  # Descuenta el retiro del saldo
        print(f"Retiro exitoso. Nuevo saldo: ${saldo:.2f}")  # Confirma retiro y muestra saldo
        break  # Termina el ciclo al concretar el retiro
else:  # Se ejecuta si el ciclo termina sin hacer break (sin intentos)
    print("Se agotaron los 3 intentos.")  # Avisa que se agotaron los intentos

