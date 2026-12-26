""" Tabla multiplicar
Escribir un programa que muestre por pantalla la tabla de multiplicar del 1 al 10"""

for tabla in range(1, 11):
    print("                                     ")
    print(f"Tabla de multiplicar del {tabla}")
    print("----------------------------------")
    print("                                     ")
    for i in range(0, 11):
        multiplicacion = tabla * i
        print(f"{tabla} x {i} = {multiplicacion}")