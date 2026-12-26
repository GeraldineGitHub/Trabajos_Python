""" Búsqueda binaria
Implementar la función: busquedaBinaria(int [] arreglo, int valorBuscado) que recibe un arreglo de enteros y 
un valor a buscar, y devuelve la posición del valor buscado, o -1 si el valor no se encuentra"""

def busqueda_binaria(arreglo, valor_buscado):

    inicio = 0
    fin = len(arreglo) - 1

    while inicio <= fin:

        medio = (inicio + fin) // 2

        if arreglo[medio] == valor_buscado:
            return medio

        elif valor_buscado < arreglo[medio]:
            fin = medio - 1

        else:
            inicio = medio + 1

    return -1


print(busqueda_binaria([10, 20, 30, 40, 50, 60, 70], 50))