
# Juego de Sintonía

import random

def elegir_dificultad():
    print("NIVEL DE DIFICULTAD")
    print("1. Fácil")
    print("2. Medio")
    print("3. Difícil")

    opcion = input("Seleccione la dificultad: ")

    while opcion != "1" and opcion != "2" and opcion != "3":
        print("Opción no válida. Intente nuevamente.")
        opcion = input("Seleccione la dificultad: ")

    if opcion == "1":
        return 10
    elif opcion == "2":
        return 6
    elif opcion == "3":
        return 3


def generar_numero():
    return random.randint(1, 100)

def jugar(intentos):
    numero_secreto = generar_numero()
    intentos_usados = 0
    resultado = "Perdió"

    while intentos_usados < intentos:
        frecuencia = int(input("Ingrese la frecuencia (Hz): "))

        while frecuencia < 0 or frecuencia > 100:
            print("Frecuencia inválida. Ingrese un valor entre 0 y 100 Hz.")
            frecuencia = int(input("Ingrese la frecuencia (Hz)"))

        intentos_usados += 1

        if frecuencia == numero_secreto:
            print("¡Felicidades! Has encontrado la frecuencia de resonancia correcta.")
            resultado = "Ganó"
            break

        elif frecuencia < numero_secreto:
            print("La frecuencia secreta es mayor. ¡Intenta de nuevo!")

        else:
            print("La frecuencia secreta es menor. ¡Intenta de nuevo!")

        intentos_restantes = intentos - intentos_usados
        print(f"Intentos restantes: {intentos_restantes}")

    return resultado, intentos_usados


#Ahora vamos a crear un historial de los intentos realizados por el jugador, para un seguimiento más detallado de su desempeño en el juego.

historial = []


# En este momento, ya definimos las funciones principales. Ahora lo que sigue es darle una ejecución al programa para que pueda ser jugado.


while True:
    intentos = elegir_dificultad()

    resultado, intentos_usados = jugar(intentos)

    historial.append((resultado, intentos_usados))

    print(f"Resultado del juego: {resultado}")
    print(f"Intentos utilizados: {intentos_usados}")

    continuar = input("¿Desea jugar otra partida? (s/n): ").lower()

    while continuar != "s" and continuar != "n":
        print("Respuesta no válida. Ingrese s o n.")
        continuar = input("¿Desea jugar otra partida? (s/n): ").lower()

    if continuar == "n":
        break

print("\n-------- HISTORIAL DE PARTIDAS --------")

for partida in historial:
    print(f"Resultado: {partida[0]} | Intentos: {partida[1]}")
