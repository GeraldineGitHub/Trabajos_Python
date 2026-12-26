""" Números expansivos
Los números expansivos se definen de la siguiente forma:

El primer número expansivo es el 1
Dado un número expansivo x, para calcular el siguiente se ha de sustituir cada grupo de n cifras consecutivas iguales que aparezcan en x (por ejemplo, 3333) por número n seguido de la cifra que se repite (en el ejemplo 43)
Así, los primeros números expansivos son:
1 -> "un uno": 11
11 -> "dos unos": 21
21 -> "un dos, un uno": 1211
1211 -> "un uno, un dos, dos uno": 111221
Se pide programar:

una función "expand" que, dado un arreglo con las cifras de un número expansivo genere el siguiente
una función "list2num" que, dado un arreglo con las cifras de un número expansivo, devuelva el número correspondiente"""

def expand (num):

    salida = " "
    valor = num[0]
    cont = 1

    for i in range(1, len(num)):
        if num[i] == valor: 
            cint += 1
        else:
            result += str (cont)
            result += str(valor)
            valor = num[i]
            cont = 1
    result += str(cont)
    result += str(valor)
    return result 

expansivo ="1"
for i in range(10):
    print(expand(expansivo))
