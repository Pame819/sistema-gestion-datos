def capturar_info_inicial():
    """
    Objetivo: Capturar datos básicos del operador del sistema.
    Cumple con la Lección 2 del proyecto.
    """
    print("--- Registro de Operador ---")
    # Declaración de variables para capturar datos 
    nombre_usuario = input("Ingrese su nombre: ")
    tipo_usuario = input("Ingrese su rol (Admin/Invitado): ")
    
    # Uso de f-strings para confirmar el ingreso 
    print(f"\nBienvenido {nombre_usuario}, has ingresado como {tipo_usuario}.\n")
    
    return {"nombre": nombre_usuario, "rol": tipo_usuario}