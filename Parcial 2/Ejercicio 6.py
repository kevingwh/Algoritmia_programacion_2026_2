#Maquina dispensadora.


#Primero definimos el diccionario con los 5 productos y su respectivo precio (en pesos colombianos)
productos = {
    "Agua": 2000,
    "Gaseosa": 3500,
    "Papas": 3000,
    "Galletas": 1000,
    "Chocolatina": 2000,
}

def mostrar_productos():
    print("\nPRODUCTOS DISPONIBLES")

    for producto, precio in productos.items():
        print(f"{producto}: ${precio}")


def verificar_producto(producto_elegido):
    if producto_elegido in productos:
        return True
    else:
        print("Producto no disponible.")
        return False

def verificar_pago(precio, dinero):
    if dinero < precio:
        print(f"Dinero insuficiente. Te faltan ${precio-dinero}.")
        return False
    return True

def dispensar_producto():

    mostrar_productos()

    producto_elegido = input("\n¿Qué producto desea comprar?: ").strip().capitalize()

    while not verificar_producto(producto_elegido):
        producto_elegido = input("Ingrese un producto válido: ").strip().capitalize()

    precio = productos[producto_elegido]

    while True:
        dinero_ingresado = input("Ingrese el dinero: ")

        if dinero_ingresado.isdigit():
            dinero = int(dinero_ingresado)

            if verificar_pago(precio, dinero):
                break
        else:
            print("Ingrese un valor numérico válido.")

    devolucion = dinero - precio

    print(f"\nProducto seleccionado: {producto_elegido}")
    print(f"Valor del producto: ${precio:,}")
    print(f"Dinero devuelto: ${devolucion:,}")


#Una vez ya definidas las funciones principales, vamos a proseguir con la ejecucion final.

dispensar_producto()