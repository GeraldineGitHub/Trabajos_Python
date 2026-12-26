""" Decimal a binario
Escribir una función que convierta un 
número decimal en binario y otra que 
convierta un número binario en decimal"""

def decimal_binario(decimal):
    respuesta = ""
    while decimal > 0:
        resto = decimal % 2
        respuesta = respuesta + str(resto)
        decimal = decimal // 2
    return respuesta
    
def binario_decimal(binario):

    resultado = 0
    potencia = 0
    for i in range(len(binario)-1, -1, -1):
        resultado = resultado + int(binario[i]) * (2 ** potencia)
        potencia = potencia + 1
    return resultado


print(decimal_binario(13))
print(binario_decimal("1011"))
                    