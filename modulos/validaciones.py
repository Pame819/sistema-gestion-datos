def validar_entero(mensaje):
    """Valida que la entrada sea un número entero positivo."""
    while True:
        try:
            valor = int(input(mensaje))
            if valor < 0:
                print("Error: El número debe ser positivo.")
                continue
            return valor
        except ValueError:
            print("Error: Ingrese un número entero válido.")

def validar_texto(mensaje):
    """Valida que el texto no esté vacío."""
    while True:
        texto = input(mensaje).strip()
        if texto:
            return texto
        print("Error: El campo no puede estar vacío.")

def validar_precio(mensaje):
    """Valida que el precio sea un número flotante válido."""
    while True:
        try:
            valor = float(input(mensaje))
            if valor <= 0:
                print("Error: El precio debe ser mayor a 0.")
                continue
            return valor
        except ValueError:
            print("Error: Ingrese un precio válido (ej: 10.50).")