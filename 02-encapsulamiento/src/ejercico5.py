""" Punto
Crear la clase Punto que tendrá dos atributos numéricos, x e y, que representarán las coordenadas 
del punto dentro del plano. Implemente los siguientes métodos:

estaSobreElEjeX(): devuelve valor booleano
estaSobreElEjeY(): devuelve valor boolean
esElOrigenDeCoordenadas(): devuelve valor booleano
distanciaAlOrigen(): devuelve valor numérico
distancia(Punto p1, Punto p2): devuelve valor numérico
distancia(Punto p): devuelve valor numérico"""

import math

class Punto: 

    def __init__(self, x, y):
        self.__x = x
        self.__y = y

    def estaSobreElEjeX(self):
        return self.__y == 0

    def estaSobreElEjeY(self):
        return self.__x == 0

    def esElOrigenDeCoordenadas(self):
        return self.__x == 0 and self.__y == 0

    def distanciaAlOrigen(self):
        return math.sqrt(self.__x ** 2 + self.__y **2)

    def distancia(self, p):
        return math.sqrt((p.x - self.x) ** 2 + (p.y - self.y) ** 2)