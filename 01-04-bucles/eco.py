""" Eco
Escribir un programa que muestre el eco 
de todo lo que el usuario introduzca 
hasta que el usuario escriba "salir"""

eco = input("Introduzca lo que desee: ")

while eco != "salir":
    print(eco)
    eco = input("Introduzca lo que desee: ")
