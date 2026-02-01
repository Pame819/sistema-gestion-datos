from modulos import menu, gestion_datos, validaciones, datos_basicos, funciones_utiles

def ejecutar_sistema():
    # 1. Inicio: Encabezado y Captura de Usuario (Lección 2)
    funciones_utiles.imprimir_encabezado("Sistema de Gestión de datos - Python")
    usuario_actual = datos_basicos.capturar_info_inicial()
    
    # 2. Bucle principal de control (Lección 4)
    while True:
        opcion = menu.mostrar_menu()

        if opcion == "1":
            # Agregar producto con validación
            id_p = validaciones.validar_entero("Ingrese ID único: ")
            nom = validaciones.validar_texto("Ingrese nombre: ")
            pre = validaciones.validar_precio("Ingrese precio: ")
            stk = validaciones.validar_entero("Ingrese stock: ")
            
            exito, msg = gestion_datos.agregar_producto(id_p, nom, pre, stk)
            print(msg)

        elif opcion == "2":
            # Listar productos usando f-strings (Lección 1)
            productos = gestion_datos.listar_productos()
            if not productos:
                print("El inventario está vacío.")
            else:
                for p in productos:
                    # Aplicamos lógica de funciones_utiles para mostrar estado
                    estado = funciones_utiles.determinar_categoria_stock(p['stock'])
                    print(f"[{estado}] ID: {p['id']} - {p['nombre']} - ${p['precio']}")

        elif opcion == "3":
            # Buscar producto
            id_busqueda = validaciones.validar_entero("ID a buscar: ")
            p = gestion_datos.buscar_producto(id_busqueda)
            print(f"Resultado: {p}" if p else "No encontrado.")

        elif opcion == "4":
            # Eliminar producto
            id_eliminar = validaciones.validar_entero("ID a eliminar: ")
            if gestion_datos.eliminar_producto(id_eliminar):
                print("Producto eliminado.")
            else:
                print("ID no encontrado.")

        elif opcion == "5":
            # Generar el reporte antes de salir 
            funciones_utiles.generar_reporte_resumen(gestion_datos.listar_productos(), usuario_actual)
            funciones_utiles.despedida()
            break
        
        else:
            print("Opción inválida. Intente de nuevo.")
            continue

if __name__ == "__main__":
    ejecutar_sistema()