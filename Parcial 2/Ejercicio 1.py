##vOLTAJES SUBESTACION

voltajes = [
    119.5, 120.2, 118.2, 121.0, 122.4, 120.7, 
    119.0, 117.7, 118.6, 120.3, 123.1, 124.5,
    121.1, 120.3, 119.7, 118.8, 117.1, 120.0,
    122.1, 123.7, 121.3, 119.4, 118.8, 120.0
]

def calcular_promedio(lista):
    promedio= sum(lista)/ len(lista)
    return promedio

def obtener_extremos(lista):
    máximo = max (lista)
    mínimo = min (lista)

    return máximo, mínimo

def contar_sobre_promedio(lista):
    promedio = calcular_promedio(lista)
    contador= 0

    for voltaje in lista:
        if voltaje > promedio:
            contador += 1
    return contador

#Ejecución del programa:

promedio = calcular_promedio(voltajes)
mayor, menor = obtener_extremos(voltajes)
horas_sobre_promedio= contar_sobre_promedio(voltajes)

print ("Voltaje promedio:", promedio, "V")
print ("Voltaje máximo:", mayor, "V")
print ("Voltaje mínimo:", menor, "V")
print ("Horas por encima del promedio:", horas_sobre_promedio)