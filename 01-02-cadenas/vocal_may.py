frase = input("Introduce una frase: ")
vocal = input("Introduce una vocal: ")

resultado = " "
for cada_letra in frase: 
    if cada_letra == vocal:
        resultado = resultado + cada_letra.upper()
    else: 
        resultado = resultado + cada_letra 
print(f"La frase es: {resultado}")