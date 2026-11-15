##Notas de estudiantes


notas = {
    "Harry": [3.8, 4.0, 4.2],
    "Ron": [3.2, 3.8, 2.8],
    "Hermione": [5.0, 5.0, 5.0],
    "Draco": [4.5, 4.2, 5.0],
    "Neville": [2.5, 3.0, 3.2]
}

def calcular_promedio(notas):
    promedios = {}

    for estudiante, calificaciones in notas.items():
        promedio = sum(calificaciones) / len(calificaciones)
        promedios[estudiante] = promedio

    return promedios

def calcular_promedio_ponderado(notas):
    promedios = {}

    for estudiante,calificaciones in notas.items():
        ponderado = (
            calificaciones [0]*0.30+
            calificaciones [1]*0.30+
            calificaciones [2]*0.40
        )

        promedios[estudiante]= ponderado

    return promedios

def mejor_estudiante(notas):
    ponderados = calcular_promedio_ponderado(notas)

    mejor = ""
    mayor_promedio = 0

    for estudiante, ponderado in ponderados.items():
        if ponderado > mayor_promedio:
            mayor_promedio = ponderado
            mejor = estudiante

    return mejor, mayor_promedio


def mostrar_aprobados(notas):
    ponderados = calcular_promedio_ponderado(notas)

    for estudiante, ponderado in ponderados.items():
        if ponderado >= 3.0:
            print(f"{estudiante}: Aprobó la clase de McGonagall.")
        else:
            print(f"{estudiante}: Reprobó la clase de McGonagall.")


#Ejecución del programa: Una vez definidas las funciones, procedemos a probarlas y comprobar que todo está funcionando en orden y vemos los resultados de cada estudiante.

#Seguiremos el mismo orden inicial de promedios simples, ponderados, mejor estudiante y estudiantes aprobados.


#PROMEDIOS SIMPLES

print("===== Promedios simples =====")
promedios = calcular_promedio(notas)

for estudiante, promedio in promedios.items():
    print(f"{estudiante}: {promedio:.2f}")

#PROMEDIOS PONDERADOS

print("\n===== PROMEDIOS PONDERADOS =====")
ponderados = calcular_promedio_ponderado(notas)

for estudiante, ponderado in ponderados.items():
    print(f"{estudiante}: {ponderado:.2f}")


#MEJOR ESTUDIANTE

print("\n===== MEJOR ESTUDIANTE =====")
mejor, mayor_promedio = mejor_estudiante(notas)
print(f"El mejor estudiante es {mejor} con {mayor_promedio:.2f}")

#ESTUDIANTES APROBADOS

print("\n===== RESULTADOS DE MCGONAGALL =====")
mostrar_aprobados(notas)
