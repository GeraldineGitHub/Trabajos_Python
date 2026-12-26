""" Inversión
Escribir un programa que pregunte al usuario una cantidad a invertir, el interés anual y el número de años, y muestre por pantalla el capital obtenido en la inversión"""

inversion = float(input("Cantidad que desea invertir: "))
interes = float(input("Ingrese el interes anual: "))
año = int(input("Ingrese cantidad de años: "))

resultado = inversion * (1 + interes / 100) ** año

print(f"El capital obtenido en la inversion de {inversion} es: {resultado}")