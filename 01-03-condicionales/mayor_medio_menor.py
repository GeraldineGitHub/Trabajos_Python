""" Mayor, medio y menor
Leer tres valores numéricos enteros, indicar cual es el mayor, cuál es el del medio y cuál el menor. 
Considerar que los tres valores son diferentes"""

a = int(input("Ingrese un numero: "))
b = int(input("Ingrese otro numero entero: "))
c= int(input("Ingrese otro numero entero: "))

if a > b and a > c:
  mayor = a
  if b > c:
     medio = b
     menor = c
  else:
    medio = c 
    menor = b
elif b > a and b > c:
  mayor = b 
  if a > c:
    medio = a
    menor = c
  
  else:
    medio = c
    menor = b
else:
  mayor = c
  if b > a:
    medio = b 
    menor = a
  else: 
    medio = a
    menor = b
print(f"El mayor es {mayor}")
print(f"El del medio es {medio}")
print(f"El menor es {menor}")
    
     
