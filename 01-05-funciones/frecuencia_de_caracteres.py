""" Fecuencia de caracteres
Escribir un programa que reciba una cadena de 
caracteres y devuelva un diccionario con cada palabra 
que contiene y su frecuencia. Escribir otra función 
que reciba el diccionario generado con la función 
anterior y devuelva una tupla con la palabra más 
repetida y su frecuencia"""

def frecuencia_caracteres(frase):
    frecuencia = {}
    palabras = frase.split()
    for i in palabras:
        if i in frecuencia: 
           frecuencia[i] += 1
        else: 
            frecuencia[i] = 1
    return frecuencia

def palabra_mas_repetida(frecuencia):
    cantidad_mayor = 0
    palabra_mayor = ""

    for i in frecuencia:
        if frecuencia[i] > cantidad_mayor:
            cantidad_mayor = frecuencia[i]
            palabra_mayor = i
    return (palabra_mayor, cantidad_mayor) 



frase = input("Ingrese una frase: ")
frecuencia = frecuencia_caracteres(frase)
print(frecuencia)

print(f"La palabra mas repetida es: {palabra_mas_repetida(frecuencia)}")


        