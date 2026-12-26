""" Caja de Ahorros
Imagina que acabas de abrir una nueva caja de ahorros en USD que te ofrece el 4% de interés al año.
 Estos ahorros debido a intereses, que no se cobran hasta finales de año, se te añaden al balance final de
tu caja de ahorros. Escribir un programa que comience leyendo la cantidad de dinero depositada en la cuenta 
de ahorros, introducida por el usuario. Después el programa debe calcular y mostrar por pantalla la cantidad
de ahorros tras el primer, segundo y tercer años. Redondear cada cantidad a dos decimales"""

dinero_depositado = float(input("Ingrese la cantidad de dinero depositada en la caja de ahorros: ")) 
primer_año = dinero_depositado * 1.04
segundo_año = primer_año * 1.04
tercer_año = segundo_año * 1.04

print(f"El balance final despues del primer año es: {primer_año:.2f} USD")
print(f"El balance final despues del segundo año es: {segundo_año:.2f} USD")
print(f"El balance final despues del tercer año es: {tercer_año:.2f} USD")