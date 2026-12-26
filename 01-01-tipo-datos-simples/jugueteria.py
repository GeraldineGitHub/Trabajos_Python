""" Juguetería
Una juguetería tiene mucho éxito en dos de sus productos: autos y muñecas. Suele hacer venta por correo y la empresa de logística les cobra por peso de cada paquete así que se debe calcular el peso de los autos y muñecas que saldrán en cada paquete a demanda. Cada auto pesa 112 g y cada muñeca 75 g. Escribir un programa que lea el número de autos y muñecas vendidos en el último pedido y calcule el peso total del paquete que será enviado"""

cantidad_autos = int(input("Ingrese la cantidad de autos vendidos: "))
cantidad_muñecas = int(input("Ingrese la cantidad de muñecas vendidas: "))

peso_muñeca = 75 * cantidad_muñecas
peso_auto = 112 * cantidad_autos

peso_total = peso_muñeca + peso_auto

print(f"El peso total del paquete es: {peso_total} gramos")          

##otra forma de hacerlo sin pedirle al usuario la cantidad de autos y muñecas, es definiendo las variables directamente:        

cantidad_autos = 3
cantidad_muñecas = 4

peso_muñeca = 75 * cantidad_muñecas
peso_auto = 112 * cantidad_autos

peso_total = peso_muñeca + peso_auto

print(f"El peso total del paquete es: {peso_total} gramos")