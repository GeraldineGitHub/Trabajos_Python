""" Fecha de nacimiento
Escribir un programa que pregunte al usuario la 
fecha de su nacimiento en formato dd/mm/aaaa y
 muestra por pantalla, el día, el mes y el año"""

fecha = input("Ingrese su fecha de nacimiento en formato dd/mm/aaaa: ")

dia = fecha[0:2]
mes = fecha[3:5]
año = fecha[6:10]

print(f"Naciste el día {dia} en el mes {mes} y en el año {año}")