""" Contraseña
Escribir un programa que almacene la cadena de caracteres contraseña en una variable, pregunte al 
usuario por la contraseña hasta que introduzca la contraseña correcta"""

contraseña = "1234Miel"

a = input("Introduzca su contraseña: ")

while a != contraseña:
    a = input("Contraseña incorrecta. Inténtelo nuevamente: ")

print("Contraseña correcta")