""" Suma y Cociente
Escribir un programa que lea dos valores enteros e informe la suma y su cociente"""

valor1 = int(input("Ingresa un número entero: "))
valor2 = int(input("Ingresa otro número entero: "))

if valor2 == 0:
    print("ERROR: el número ingresado debe ser distinto de 0")
else:
    suma = valor1 + valor2
    division = valor1 / valor2

    print(f"La suma de esos números es: {suma}")
    print(f"La división de esos números es: {division}") 