""" Círculo
Implementar una clase que modele un círculo, del que se desea manipular (obtener y cambiar):

radio
diámetro
perímetro
área"""

import math

class Circulo:
    def __init__(self, radio):
        self.__radio = radio

    def radio(self):
        return self.__radio

    def diametro(self):
        return self.__radio * 2

    def perimetro(self):
        return self.diametro() * math.pi

    def area(self):
        return math.pi * self.__radio**2
    