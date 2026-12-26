""" Letras / Palabras
Escribir un programa que pida al usuario 
una palabra y luego muestre por pantalla 
una a una las letras de la palabra 
introducida empezando por la última"""

palabra = input("Ingrese una palabra: ")

resultado = ""
for i in range(len(palabra)-1, -1, -1):
    resultado = resultado + palabra[i]
    print(f"{resultado}")