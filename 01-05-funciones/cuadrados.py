""" Cuadrados
Escribir una función que reciba una 
muestra de números en una lista y 
devuelva otra lista con sus cuadrados"""

def cuadrados(lista):
    resultado = []
    for i in lista:
        resultado.append(i**2)
    return resultado

print(cuadrados([10, 20, 30, 40]))