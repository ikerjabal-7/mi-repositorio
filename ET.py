def validar_opcion_menu(minimo, maximo):
    while True:
        try:
            opcion = int(input(f"Seleccione una opción ({minimo}-{maximo}): "))
            if minimo <= opcion <= maximo:
                return opcion
            else:
                print(f"Error: La opción debe estar entre {minimo} y {maximo}.")
        except ValueError:
            
            print("Error: Por favor, ingrese un número entero válido.")

 
def validar_precio_positivo():
    while True:
        try:
            precio = int(input("Ingrese el precio del producto: $"))
            if precio > 0:
                return precio
            print("Error: El precio debe ser mayor a 0.")
        except ValueError:
            print("Error: Debe ingresar un número entero.")


def buscar_producto(sistema_datos, codigo):
    if codigo in sistema_datos:
        return sistema_datos[codigo]
    return None


def agregar_producto(sistema_datos):
    print("\n--- REGISTRAR NUEVO PRODUCTO ---")
    codigo = input("Ingrese el código único del producto: ").strip().upper()
    
    if buscar_producto(sistema_datos, codigo) is not None:
        print("Error: Ese código ya está registrado.")
        return

    nombre = input("Ingrese el nombre del producto: ")
    precio = validar_precio_positivo()
    
    sistema_datos[codigo] = {
        "nombre": nombre,
        "precio": precio
    }
    print(f"¡Producto '{nombre}' agregado con éxito!")


def consultar_producto(sistema_datos):

    print("\n--- CONSULTAR PRODUCTO ---")
    codigo = input("Ingrese el código a buscar: ").strip().upper()
    
    producto = buscar_producto(sistema_datos, codigo)
    
    if producto:
        print("\n--- Datos del Producto ---")
        print(f"Código: {codigo}")
        print(f"Nombre: {producto['nombre']}")
        print(f"Precio: ${producto['precio']}")
    else:
        print("Error: El producto no existe en el sistema.")


def modificar_producto(sistema_datos):
    print("\n--- MODIFICAR PRODUCTO ---")
    codigo = input("Ingrese el código del producto a modificar: ").strip().upper()
    
    producto = buscar_producto(sistema_datos, codigo)
    
    if producto:
        print(f"Producto encontrado: {producto['nombre']} (Precio actual: ${producto['precio']})")
        
        nuevo_nombre = input("Ingrese nuevo nombre (o presione Enter para mantener el actual): ")
        if nuevo_nombre:
            producto['nombre'] = nuevo_nombre
            
        print("¿Desea cambiar el precio?")
        
        producto['precio'] = validar_precio_positivo()
        print("¡Registro modificado con éxito!")
    else:
        print("Error: No se puede modificar. El código no existe.")


def eliminar_producto(sistema_datos):
    print("\n--- ELIMINAR PRODUCTO ---")
    codigo = input("Ingrese el código del producto a eliminar: ").strip().upper()
    
    producto = buscar_producto(sistema_datos, codigo)
    
    if producto:
        del sistema_datos[codigo]
        print(f"¡El producto con código {codigo} fue eliminado exitosamente!")
    else:
        print("Error: No se puede eliminar. El código no existe.")


def programa_principal():
    
    base_datos_productos = {} 
    
    while True:
        print("\n================================")
        print("      SISTEMA DE GESTIÓN        ")
        print("================================")
        print("1. Registrar Producto")
        print("2. Consultar Producto")
        print("3. Modificar Producto")
        print("4. Eliminar Producto")
        print("5. Salir")
        print("================================")
        
        opcion = validar_opcion_menu(1, 5)
        
        if opcion == 1:
            agregar_producto(base_datos_productos)
        elif opcion == 2:
            consultar_producto(base_datos_productos)
        elif opcion == 3:
            modificar_producto(base_datos_productos)
        elif opcion == 4:
            eliminar_producto(base_datos_productos)
        elif opcion == 5:
            print("Cerrando el sistema. ¡Hasta luego!")
            break 

if __name__ == "__main__":
    programa_principal()