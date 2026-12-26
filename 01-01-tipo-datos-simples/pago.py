"""Pago
Escribir un programa que pregunte al usuario por el número de horas
trabajadas y el coste por hora. Después debe mostrar por pantalla
el pago que le corresponde.
"""

horas_trabajadas = int(input("Ingrese las horas trabajadas: "))
coste_hora = float(input("Ingrese el coste por hora: "))

resultado = horas_trabajadas * coste_hora

print(f"El pago que le corresponde es: {resultado}")
