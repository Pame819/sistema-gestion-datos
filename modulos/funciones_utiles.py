import site


def imprimir_encabezado(titulo):
    """
    Crea un encabezado visualmente claro para la consola.
    """
    print("=" * 40)
    print(f"{titulo.upper()}".center(40))
    print("=" * 40)

def determinar_categoria_stock(cantidad):
    """
    Aplica lógica condicional para categorizar el inventario.
    Basado en el requerimiento de lógica anidada
    """
    if cantidad == 0:
        return "AGOTADO"
    elif cantidad <= 5:
        return "STOCK CRÍTICO"
    elif cantidad <= 20:
        return "STOCK BAJO"
    else:
        return "STOCK SUFICIENTE"
        
def calcular_valor_total_recursivo(lista_productos, indice=0):
    """
    Calcula el valor total del inventario (precio * stock) 
    usando recursividad.
    """
    # Caso base: cuando llegamos al final de la lista
    if indice == len(lista_productos):
        return 0
    
    # Cálculo actual
    p = lista_productos[indice]
    valor_actual = p['precio'] * p['stock']
    
    # Llamada recursiva sumando el valor actual al resto de la lista
    return valor_actual + calcular_valor_total_recursivo(lista_productos, indice + 1)

def generar_reporte_resumen(productos, usuario):
    """
    Genera un informe final del sistema utilizando 
    estructuras de datos y f-strings.
    """
    print("\n" + "="*40)
    print("REPORTE DE GESTIÓN FINAL".center(40))
    print("="*40)
    print(f"Operador: {usuario['nombre']}")
    print(f"Rol: {usuario['rol']}")
    print(f"Total de productos únicos: {len(productos)}")
    
    if productos:
        total_invertido = calcular_valor_total_recursivo(productos)
        print(f"Valor total del inventario: ${total_invertido:.2f}")
    else:
        print("Inventario vacío: $0.00")
    
    print("="*40)

def despedida():
    """Procedimiento para cierre del programa."""
    print("\nCerrando sesión - ¡Gracias por usar nuestro sistema!")
    print("Desarrollado para el Proyecto Módulo #3 - Alkemy.")