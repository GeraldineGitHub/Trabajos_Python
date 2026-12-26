""" Precio
Escribir un programa que pregunte por consola 
el precio de un producto en pesos con dos decimales
 y muestre por pantalla el número de pesos y el 
 número de centavos del precio introducido"""

precio = float(input("Ingrese el precio del producto: "))

pesos = int(precio)
centavos = int((precio - pesos)*100)

print(f"El precio tiene {pesos} pesos y {centavos} centavos.")