""" Tipo impositivo
Los tramos impositivos para la declaración de la renta anual en un determinado país son los siguientes:

Renta	                     Tipo impositivo
Menos de 10000 USD              	5%
Entre 10000 USD y 20000 USD     	15%
Entre 20000 USD y 35000 USD	        20%
Entre 35000 USD y 60000 USD	        30%
Más de 60000 USD	                45%
Escribir un programa que pregunte al usuario su renta anual y muestre por pantalla el tipo impositivo 
que le corresponde"""

renta = float(input("Ingrese su renta anual: "))

if renta < 10000: 
    print(f"Tipo impositivo: 5% ")
elif renta > 10000 and renta < 20000:
    print(f"Tipo impositivo: 15% ")
elif renta > 20000 and renta < 35000:
    print(f"Tipo impositivo: 20% ")
else: 
    print(f"Tipo impositivo: 45%")
