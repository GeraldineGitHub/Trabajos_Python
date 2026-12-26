"""
Teléfono sin prefijo ni extensión Los teléfonos de una empresa tienen  el siguiente formato prefijo-número-extension 
donde el prefijo es el código del país +54, y la extensión tiene cuatro dígitos (por ejemplo +54-9115847-1056). 
Escribir un programa que pregunte por un número de teléfono con este formato y muestre por pantalla el número de teléfono 
sin el prefijo y la extensión """

numero = (input("Ingrese un numero de telefono, ingresando primero el prefijo, luego el numero y por ultimo la extension: ")) 
if len(numero) != 16:
    print("El numero ingresado no tiene el formato correcto")
else: 
    print(f"Elnumero de telefono sin prefijo es: {numero[4:11]}")
    