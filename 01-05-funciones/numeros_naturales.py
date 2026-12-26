""" Números naturales
Desarrollar una función que muestre por pantalla los 
primeros n números naturales considerando al 0 (cero) 
como primer número natural, siendo n un valor que se 
pasa por parámetro"""

def primeros_n_naturales(n):
    resultado = 0
    for i in range(0, n+1):
        print(i)
    

primeros_n_naturales(5)


