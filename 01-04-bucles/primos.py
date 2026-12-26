""" Primo
Escribir un programa que pida al usuario un número entero y muestre por pantalla si es un número primo o no"""

def es_primo(numero):
    if numero < 2: 
        raise ValueError("El numero debe ser mayor a 1")
    for i in range(2, numero//2 + 1):
        if numero%i == 0:
            return False
    return True

def main():
    
    print(es_primo(2))
    print(es_primo(4))
    print(es_primo(15))
    print(es_primo(7))

    aux = int(input("Ingrese hasta donde quiere numeros primos: "))
    for i in range(2, aux): 
        if es_primo(i):
            print(i)

if __name__ == "__main__": 
    main() 
     