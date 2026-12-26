""" Carrito de compras
Escribir un programa que pregunte por 
consola por los productos de un carrito
 de compras, separados por comas, y 
 muestre por pantalla cada uno de los 
 productos en una línea distinta"""

productos = input(" Ingrese los productos que lleva en el carrito separandolos con una , : ")

carrito = ""
for cada_caracter in productos: 
    if cada_caracter == ",":
        print(carrito)
        carrito = ""
    else:
        carrito = carrito + cada_caracter
print(carrito)    