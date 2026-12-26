""" Figuras
En el método main de la clase TestInterface declarar un arreglo de 
N figuras (Interface). Las figuras pueden ser cuadrados, círculos y 
rectángulos. Todos responden al mensaje area. Mostrar en consola el 
siguiente mensaje: "De un total de N figuras, el área total es de 
..."""

import math
from ABC import abstracMethod
class Figura(ABC):

    @abstracMethod
    def area(self):
        pass

class cuadrado(Figura):
    def __init__(self, lado):
         self.__lado = lado

    def area(self):
        return self.__lado * self.__lado

class Circulo(Figura):
    def __init__(self, radio):
        self.__radio = radio

    def area(self):
        return math.pi * self.__radio**2

class Rectangulo(Figura):
    def __init__(self, base, altura):
        self.__base = base
        self.__altura = altura

    def area(self):
        return self.__base * self.__altura 