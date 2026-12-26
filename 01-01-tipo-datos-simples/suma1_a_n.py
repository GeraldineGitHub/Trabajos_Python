""" Suma 1 a n
Escribir un programa que lea un entero positivo, n, introducido por el usuario y después muestre en pantalla la suma de todos los enteros desde 1 hasta n. La suma de los n primeros enteros positivos puede ser calculada de la siguiente forma suma = n(n+1)/2"""

numero = int(input("Ingrese un numero entero positivo: "))

if numero <= 0:
    print("Error: debe ingresar un numero entero positivo.")
else:
    resultado = numero * (numero + 1) / 2
    print(f"La suma de los enteros desde 1 hasta el numero ingresado es: {resultado}")