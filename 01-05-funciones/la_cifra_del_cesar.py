""" La cifra del César
Encriptar un mensaje usando el método de "la cifra 
del césar", que consiste en correr cada letra 
-considerando la posición de cada una en el alfabeto- 
una determinada cantidad de lugares. 
Ejemplo: si el corrimiento es de 2 lugares, 
la palabra "HOLA" se transforma en "JQNC". 
Si el alfabeto termina antes de poder correr 
la cantidad de lugares necesarios, se vuelve a 
comenzar desde la letra "a"""

def cifra_cesar(mensaje, corrimiento):

    alfabeto = "abcdefghijklmnopqrstuvwxyz"
    resultado = ""

    for i in mensaje.lower():
        posicion = alfabeto.index(i)
        nueva_posicion = (posicion + corrimiento) % 26
        resultado = resultado + alfabeto[nueva_posicion]

    return resultado


print(cifra_cesar("HOLA", 2))