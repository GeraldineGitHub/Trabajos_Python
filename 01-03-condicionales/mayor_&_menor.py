""" Mayor y Menor
Leer dos valores numéricos enteros e indicar cual es el mayor y cual es el menor. Considerar que ambos 
valores son diferentes"""

a = int(input("Ingrese un numero: "))
b = int(input("Ingrese otro numero entero: "))

if a > b: 
    print(f"{a} es mayor que {b}")
    print(f"{b} es menor que {a}")
else:
    print(f"{a} es menor que {b}")
    print(f"{b} es mayor que {a}")