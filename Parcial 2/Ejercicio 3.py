#Laboratorio circuitos eléctricos

inventario = {
    "Resistencia 10k": {
        "cantidad": 20,
        "precio": 500
    },
    "Capacitor 100uF": {
        "cantidad": 10,
        "precio": 1250
    }
}

def agregar_componente(diccionario, nombre, cantidad, precio):
    if nombre in diccionario:
        diccionario[nombre]["cantidad"] += cantidad
        diccionario [nombre]["precio"] = precio
    else:
        diccionario [nombre]= {
            "cantidad": cantidad,
            "precio": precio
        }

def eliminar_componente (diccionario, nombre):
    if nombre in diccionario:
        del diccionario[nombre]
        print ("Componente eliminado correctamente")
    else:
        print ("El componente no existe")


def calcular_valor_total (diccionario):
    total = 0

    for nombre in diccionario:
        total += diccionario[nombre]["cantidad"]*diccionario[nombre]["precio"]
    return total


def mostrar_inventario(diccionario):
    if not diccionario:
        print("El inventario está vacío")
    else:
        for nombre in diccionario:
            cantidad = diccionario [nombre]["cantidad"]
            precio = diccionario [nombre]["precio"]

            print (f"Componente: {nombre} | Cantidad: {cantidad} | Precio: {precio}")


#Ejecución del programa: Ahora que ya definimos las funciones, se implementa el menú interactivo para gestionar el inventario.

while True:
    print("\n===== INVENTARIO DEL LABORATORIO =====")
    print("1. Agregar componente")
    print("2. Eliminar componente")
    print("3. Calcular valor total")
    print("4. Mostrar inventario")
    print("5. Salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        nombre = input("Ingrese el nombre del componente: ")
        cantidad = int(input("Ingrese la cantidad: "))
        while cantidad <= 0:
            print("La cantidad debe ser mayor que cero")
            cantidad =int(input("Ingrese la cantidad nuevamente: "))


        precio = float(input("Ingrese el precio unitario: "))
        while precio < 0:
            print("El precio no puede ser negativo")
            precio = float(input("Ingrese el precio nuevamente: "))

        agregar_componente(inventario, nombre, cantidad, precio)
        print("Componente agregado correctamente.")

    elif opcion == "2":
        nombre = input("Ingrese el componente que desea eliminar: ")

        eliminar_componente(inventario, nombre)

    elif opcion == "3":
        total = calcular_valor_total(inventario)
        print(f"El valor total del inventario es: ${total:,.2f}")

    elif opcion == "4":
        mostrar_inventario(inventario)

    elif opcion == "5":
        print("Saliendo del programa...")
        break

    else:
        print("Opción no válida. Intente nuevamente.")