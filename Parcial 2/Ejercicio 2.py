##Calculadora

def suma (a, b):
    return a+b

def resta (a, b):
    return a-b

def multiplicacion (a, b):
    return a*b

def division (a, b):
    if b == 0:
        return "Error: División por cero"
    return a/b

def potencia (base, exponente):
    resultado = 1

    for i in range(exponente):
        resultado = multiplicacion(resultado, base)
    return resultado

def raiz_cuadrada (x):
    if x < 0:
        return "Error: No existen raíces reales"

    if x ==0:
        return 0

    inferior = 0
    superior = max (1, x)

    for i in range (100):
        medio =(inferior + superior)/ 2
        cuadrado = multiplicacion(medio, medio)

        if cuadrado > x:
            superior = medio
        else:
            inferior = medio
    return (inferior + superior) / 2

def factorial (n):
    if n < 0 or not isinstance(n, int):
        return "Error: Ingrese un número no negativo"

    resultado = 1

    for i in range (1, n+1):
        resultado = multiplicacion(resultado, i)

    return resultado


def inversa(x):
    if x == 0:
        return "Error: el cero no tiene inversa"

    return division (1, x)

#Ejecución del programa: Una vez definidas las funciones, procedemos a probarlas y comprobar que todo está funcionando en orden.

print("Suma: ", suma (5, 3))
print ("Resta: ", resta (5, 3))
print ("Multiplicación: ", multiplicacion (5, 3))
print ("División: ", division (5, 0)) # En este caso vamos a comprobar que la función de división arroja un error al intentar dividir entre cero

print ("Potencia: ", potencia (2, 3))
print ("Raíz cuadrada: ", raiz_cuadrada (25))


print ("Factorial: ", factorial (5))
print ("Inversa: ", inversa (5))