""" Panadería
Una panadería vende bolsas de pan a ARS 2000 cada una. El pan que no es el día tiene un descuento del 60%. 
Escribir un programa que comience leyendo el número de bolsas vendidas que no son del día. Después el programa
debe mostrar el precio habitual de una bolsa de pan, el descuento que se le hace por no ser fresca y el coste 
final total"""

cantidad_bolsas = int(input("Ingrese la cantidad de bolsas de pan vendidas que no son del dia: ")) 
precio_habitual = 2000 
descuento = 0.60 
coste_final = (cantidad_bolsas * precio_habitual)*(1-descuento) 
print(f"El precio habitual de una bolsa de pan es: {precio_habitual} ARS") 
print(f"El descuento que se le hace por no ser fresca es: {descuento*100}%")
print(f"El coste final total es: {coste_final} ARS")