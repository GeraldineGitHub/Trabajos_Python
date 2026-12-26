""" Primo
Escribir un programa que pida al usuario
 un número entero y muestre por pantalla
   si es un número primo o no"""

numero = int(input("Ingrese un numero entero positivo: "))

primo = True

for i in range(2, numero):
    if numero % i == 0:
        primo = False
if primo:
    print("Es un número primo")
else:
    print("No es un número primo")