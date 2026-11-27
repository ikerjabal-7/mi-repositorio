def mostrar_menu():
    print("===MENÚ PRINCIPAL===")
    print("1. Agregar libro")
    print("2. Buscar libro")
    print("3. Eliminar libro")
    print("4. Actualizar destacados")
    print("5. Mostrar libros")
    print("6. Salir")
    print("====================")

def leer_opcion():
    while True:
        entrada = input("Seleccione una opción (1-6): ")
        try:
            opcion = int(entrada)
        except ValueError:
            print("Debe ingresar un número entero.")
            continue

        if opcion < 1 or opcion > 6:
            print("Opción fuera de rango. Elija entre 1 y 6.")
        else:
            return opcion

def validar_titulo(titulo):
    if titulo.strip() == "":
        return False
    else:
        return True

def validar_paginas(paginas):
    if paginas >= 0:
        return True
    else:
        return False

def validar_ventas(ventas):
    if ventas >= 0:
        return True
    else:
        return False

def agregar_destacado(destacado):
    codigo = input("Ingrese el código del envío: ")
    if not validar_codigo(codigo):
        print("Código inválido: no puede estar vacío ni contener solo espacios.")
        return

    texto_peso = input("Ingrese el peso del envío (kg): ")
    try:
        peso = float(texto_peso)
    except ValueError:
        print("Error: el peso debe ser un valor numérico.")
        return

    if not validar_peso(peso):
        print("Peso inválido: debe ser mayor o igual que 0.")
        return

    texto_paquetes = input("Ingrese la cantidad de paquetes: ")
    try:
        paquetes = int(texto_paquetes)
    except ValueError:
        print("Error: la cantidad de paquetes debe ser un número entero.")
        return

    if not validar_paquetes(paquetes):
        print("Cantidad de paquetes inválida: debe ser un número entero mayor o igual que 0.")
        return

    envio = {
        "codigo": codigo,
        "peso": peso,
        "paquetes": paquetes,
        "especial": False,
    }
    envios.append(envio)
    print("Envío registrado correctamente.")


def buscar_envio(envios, codigo):
    buscado = codigo.lower()
    for i in range(len(envios)):
        if envios[i]["codigo"].lower() == buscado:
            return i
    return -1


def actualizar_manipulacion(envios):
    for envio in envios:
        if envio["peso"] >= UMBRAL_ESPECIAL:
            envio["especial"] = True
        else:
            envio["especial"] = False


def mostrar_envios(envios):
    actualizar_manipulacion(envios)

    if len(envios) == 0:
        print("No hay envíos registrados.")
        return

    print("\n--- LISTADO DE ENVÍOS ---")
    for i in range(len(envios)):
        envio = envios[i]
        if envio["especial"]:
            estado = "MANIPULACIÓN ESPECIAL"
        else:
            estado = "MANIPULACIÓN NORMAL"

        print(f"Código: {envio['codigo']}")
        print(f"Peso: {envio['peso']}")
        print(f"Paquetes: {envio['paquetes']}")
        print(f"Estado: {estado}")
        if i < len(envios) - 1:
            print("-" * 26)


def main():
    envios = []
    opcion = 0

    while opcion != 6:
        mostrar_menu()
        opcion = leer_opcion()

        if opcion == 1:
            agregar_envio(envios)
        elif opcion == 2:
            codigo = input("Ingrese el código a buscar: ")
            posicion = buscar_envio(envios, codigo)
            if posicion != -1:
                actualizar_manipulacion(envios)
                envio = envios[posicion]
                if envio["especial"]:
                    estado = "MANIPULACIÓN ESPECIAL"
                else:
                    estado = "MANIPULACIÓN NORMAL"
                print(f"Posición: {posicion}")
                print(f"Código: {envio['codigo']}")