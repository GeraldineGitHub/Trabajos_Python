""" Veces letra en frase
Escribir un programa en el que se 
pregunte al usuario por una frase y una 
letra, y muestre por pantalla el número 
de veces que aparece la letra en la 
frase"""

frase = input("Ingrese una frase: ")
letra = input("Ingrese una letra: ")

cantidad_letra = 0
for i in frase:
    if i == letra: 
        cantidad_letra = cantidad_letra + 1
print(f"La {letra} aparece en la frase {cantidad_letra} veces")
