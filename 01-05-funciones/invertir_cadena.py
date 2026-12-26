""" 
Invertir cadena
Escribir una función que reciba un string y lo 
devuelva invertido. 
Por ejemplo: invertirCadena("Hola"),retorna "aloH". 
Reutilice la función implementada para decir si una 
palabra es o no, un palíndromo. 
esPalindromo("neuquen") devuelve true"""

def invertir_cadena(palabra):

    resultado = ""
    for i in range(len(palabra) - 1, -1, -1):
        resultado = resultado + palabra[i]
    return resultado


def palindromo(palabra):
    return palabra == invertir_cadena(palabra)

print(invertir_cadena("hola"))
print(palindromo("hola"))
print(palindromo("neuquen"))