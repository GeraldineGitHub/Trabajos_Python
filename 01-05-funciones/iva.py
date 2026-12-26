""" IVA
Escribir una función que calcule el 
total de una factura tras aplicarle el 
IVA. La función debe recibir la 
cantidad sin IVA y el porcentaje de 
IVA a aplicar, y devolver el total de 
la factura. Si se invoca la función sin 
pasarle el porcentaje de IVA, deberá 
aplicar un 21%"""

def total_factura(factura, iva=21):
    resultado = factura * (1 + iva/100 )
    return resultado

print(total_factura(1000, 10))
print(total_factura(5000))
print(total_factura(1985,35))