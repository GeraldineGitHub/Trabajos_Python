""" Cantidad de letras
Escribir un programa que pregunte el nombre del usuario en la consola y después de que 
el usuario lo introduzca muestre por pantalla <NOMBRE> tiene <n> letras, donde <NOMBRE> 
es el nombre de usuario en mayúsculas y <n> es el número de letras que tienen el nombre"""

nombre = input("Ingrese su nombre completo: ")
print(f"{nombre.upper()} tiene {len(nombre.replace(' ', ''))} letras")

# o puedo hacerlo asi 

nombre = input("Ingrese su nombre completo: ")

cantidad = 0 
for cada_letra in nombre:
    if cada_letra != " ":
        cantidad += 1
print(f"{nombre.upper()} tiene {cantidad} letras") 