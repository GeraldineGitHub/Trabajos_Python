"""
Una pizzería vende empanadas por unidad o por docena.
Como primer paso, se pide al usuario que ingrese el precio por docena
y el precio por unidad del día. Si se compran empanadas que no se agrupen
en docenas, las adicionales se cobran por unidad.
Indicar el precio total a abonar, ingresando la cantidad de empanadas vendidas.
por ejemplo precio unitario: 2000, precio por docena: 20.000
"""
precio_docena = int(input("Ingrese el precio por docena:"))
precio_unidad = int(input("Ingrese precio por unidad: "))
cantidad_empanadas = int(input("Ingrese la cantidad de empanadas vendidas: ")) 

cantidad_docenas = cantidad_empanadas // 12  #cuantas docenas completas 
cantidad_unidades = cantidad_empanadas % 12  #cantidad unidades que sobran

precio_docenas = cantidad_docenas * precio_docena 
precio_sueltas = cantidad_unidades * precio_unidad 
precio_total = precio_docenas + precio_sueltas 
print(f"El precio total a abonar es: {precio_total}")
