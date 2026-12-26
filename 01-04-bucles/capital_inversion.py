""" Capital inversión
Escribir un programa que pregunte al usuario una cantidad a invertir, el interés anual y el número de 
años, y muestre por pantalla el capital obtenido en la inversión cada año que dura la inversión"""

inversion = float(input("Ingrese cantidad a invertir: "))
interes = int(input("Ingrese el interes anual (%): "))
años = int(input("Ingrese el numero de años: "))

for i in range(1, años + 1):
   inversion = inversion*(1 + interes/100)
   print(f"Años: {i} Inversion: {inversion:.2f} Interes: {interes} %")