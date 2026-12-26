""" Frase invertida
Escribir un programa que pida al usuario que introduzca una frase en la consola y muestre por pantalla la frase invertida"""
frase = input("Ingrese una frase: ")
print(frase)

invertida = ""
for cada_letra in frase: 
 invertida = cada_letra + invertida

print(invertida)

#con formato de funcion 

def invertir_cadena(cadena): 
    invertida = ""
    for cada_letra in cadena: 
        invertida = cada_letra + invertida 
    return invertida 

def es_palindromo(cadena):
   return cadena == invertir_cadena(cadena) 
def main(): 
    frase = input("Ingrese una frase: ")
    print(invertir_cadena(frase))

if __name__ == "__main__":
    main()  
