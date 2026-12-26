""" Búsqueda secuencial
Implementar la función: busquedaSecuencial(lista, int valorBuscado) que recibe una lista de enteros y un valor a buscar, y devuelve la posición del valor buscado, o -1 si el valor no se encuentra"""
def busquedaSecuencial(lista, buscado):

    for i in range(len(lista)):

        if lista[i] == buscado:
            return i

    return -1


def main():

    lista = [1, 2, 3, 4, -1, 5, 9]

    print(busquedaSecuencial(lista, 5))
    print(busquedaSecuencial(lista, -1))
    print(busquedaSecuencial(lista, 1))
    print(busquedaSecuencial(lista, 9))


if __name__ == "__main__":
    main()

#con while 

def busquedaSecuencial(lista, valorBuscado):
    i = 0
    while i < len(lista) and lista[i] != valorBuscado:
        i += 1
        
    if i < len(lista):
        return i
    else: return -1



lista = [10, 25, 8, 42, 17]

print(busquedaSecuencial(lista, 42)) 
print(busquedaSecuencial(lista, 100)) 
print(busquedaSecuencial(lista, 10))
