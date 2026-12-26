""" Contraseña
Escribir un programa que almacene la cadena de caracteres contraseña en una variable, pregunte al 
usuario por la contraseña e imprima por pantalla si la contraseña introducida por el usuario coincide con 
la guardada en la variable sin tener en cuenta mayúsculas y minúsculas"""

contraseña = "Python987"
contraseña_usuario = input("Ingrese su contraseña: ")

if contraseña_usuario.lower() == contraseña.lower():
    print(f"La contraseña es correcta")
else:
    print(f"La contraseña es incorrecta")