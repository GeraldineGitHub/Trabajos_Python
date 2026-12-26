""" Producto
Escribir un programa que pregunte el nombre de un producto, su precio y un número de unidades y muestre 
por pantalla una cadena con el nombre del producto seguido de su precio unitario con 6 dígitos enteros y 2 
decimales, el número de unidades con tres dígitos y el coste total con 8 dígitos enteros y 2 decimales"""

producto = input("Ingrese el nombre del producto: ")
precio = float(input("Ingrese precio del producto: "))
unidades = int(input("Ingrese la cantidad de unidades: "))

total = precio*unidades
print(f"Nombre: {producto} | Precio Unitario: {precio:09.2f} | Unidades: {unidades:03d} | Total: {total:11.2f}")