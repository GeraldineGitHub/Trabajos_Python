""" Mostrar n veces username
Escribir un programa que pregunte el nombre del usuario en la consola y un número entero e imprima por 
pantalla en líneas distintas el nombre del usuario tantas veces como el número introducido"""

nombre = input("Ingrese su nombre: ")
numero = int(input("Ingrese un numero entero: ")) 
for cada_numero in range(numero): 
    print(nombre)
    