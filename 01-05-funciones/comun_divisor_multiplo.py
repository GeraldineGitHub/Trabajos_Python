""" Común divisor múltiplo
Escribir una función que calcule el 
máximo común divisor de dos números y 
otra que calcule el mínimo común 
múltiplo"""

def  maximo_comun_divisor(numero1, numero2):
     calculo = 0
     for i in range(1, numero1 + 1):
        if numero1 % i == 0 and numero2 % i == 0:
            calculo = i
     return calculo
    

def minimo_comun_multiplo(numero1, numero2):
    for i in range(1, numero1 * numero2 + 1):
        if i % numero1 == 0 and i % numero2 == 0:
            return i

print(maximo_comun_divisor(15, 35))
print(minimo_comun_multiplo(16, 24))
