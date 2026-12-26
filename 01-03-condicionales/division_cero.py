""" División cero
Escribir un programa que pida al usuario dos números y muestre por pantalla su división. Si el divisor es 
cero el programa debe mostrar un error"""

a = int(input("Ingrese un numero: "))
b = int(input("Ingrese otro numero: "))

if b == 0:
    print(f"ERROR: No se puede dividir por 0")
else: 
    resultado = a / b 
    print(f"El resultado de la diviosion es: {resultado}")