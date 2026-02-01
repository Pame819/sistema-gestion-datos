# Lista para almacenar productos como diccionarios 
productos = []
# Set para asegurar que los IDs sean únicos 
ids_unicos = set()
# Tupla para roles de usuario inmutables 
ROLES = ('Admin', 'Invitado', 'Usuario')

def agregar_producto(id_prod, nombre, precio, stock):
    """Crea un diccionario de producto y lo añade a la lista"""
    if id_prod in ids_unicos:
        return False, "Error: El ID ya existe."
    
    nuevo_producto = {
        "id": id_prod,
        "nombre": nombre,
        "precio": precio,
        "stock": stock
    }
    productos.append(nuevo_producto)
    ids_unicos.add(id_prod)
    return True, "Producto agregado con éxito."

def listar_productos():
    """Retorna la lista completa de productos"""
    return productos

def buscar_producto(id_prod):
    """Busca un producto por su ID"""
    for p in productos:
        if p["id"] == id_prod:
            return p
    return None

def eliminar_producto(id_prod):
    """Elimina un producto de la lista y del set de IDs"""
    for i, p in enumerate(productos):
        if p["id"] == id_prod:
            productos.pop(i)
            ids_unicos.discard(id_prod)
            return True
    return False