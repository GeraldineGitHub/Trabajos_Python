correo_electronico = input("Introduzca su correo electronico:")
resultado = " "
for cada_letra in correo_electronico: 
    if cada_letra == "@":
     break
resultado = resultado + cada_letra
print(f"Su nuevo correo electronico es: {resultado} @argentina.ar")