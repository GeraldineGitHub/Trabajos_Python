""" Areas
Escribir una función que calcule el 
área de un círculo y otra que calcule 
el volumen de un cilindro usando la 
primera función"""

def area_circulo(radio):
    area = (3.14 * radio **2)
    return area

def volumen_cilindro(radio, altura):
    volumen = area_circulo(radio) * altura
    return volumen

print(area_circulo(4))
print(volumen_cilindro(4, 10))