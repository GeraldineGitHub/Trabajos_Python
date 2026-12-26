""" Media, varianza, desviación
Escribir una función que reciba una 
muestra de números en una lista y 
devuelva un diccionario con su media, 
varianza y desviación típica"""

def estadisticas(lista):
    total = 0
    for i in lista:
        total = total + i
    media = total / len(lista)   

    suma_varianza = 0

    for i in lista:
        suma_varianza = suma_varianza + (i - media) ** 2

    varianza = suma_varianza / len(lista)

    desviacion = varianza ** 0.5

    return {"Media ": media,
            "varianza ": f"{varianza:.2f}",
            "Desviacion ": f"{varianza:.2f}" 
            } 
print(estadisticas([10, 20, 30, 40, 49]))